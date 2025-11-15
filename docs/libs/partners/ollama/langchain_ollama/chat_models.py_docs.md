# File Documentation: libs/partners/ollama/langchain_ollama/chat_models.py

## File Metadata

- **Path**: `libs/partners/ollama/langchain_ollama/chat_models.py`
- **Filename**: `chat_models.py`
- **Extension**: `.py`
- **Size**: 62,937 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/ollama/langchain_ollama/chat_models.py`.

## Original Source

```py
"""Ollama chat models.

**Input Flow (LangChain -> Ollama)**

`_convert_messages_to_ollama_messages()`:

- Transforms LangChain messages to `ollama.Message` format
- Extracts text content, images (base64), and tool calls

`_chat_params()`:

- Combines messages with model parameters (temperature, top_p, etc.)
- Attaches tools if provided
- Configures reasoning/thinking mode via `think` parameter
- Sets output format (raw, JSON, or JSON schema)

**Output Flow (Ollama -> LangChain)**

1. **Ollama Response**

Stream dictionary chunks containing:
- `message`: Dict with `role`, `content`, `tool_calls`, `thinking`
- `done`: Boolean indicating completion
- `done_reason`: Reason for completion (`stop`, `length`, `load`)
- Token counts/timing metadata

2. **Response Processing** (`_iterate_over_stream()`)

- Extracts content from `message.content`
- Parses tool calls into `ToolCall`s
- Separates reasoning content when `reasoning=True` (stored in `additional_kwargs`)
- Builds usage metadata from token counts

3. **LangChain Output** (`ChatGenerationChunk` -> `AIMessage`)

- **Streaming**: Yields `ChatGenerationChunk` with `AIMessageChunk` content
- **Non-streaming**: Returns `ChatResult` with complete `AIMessage`
- Tool calls attached to `AIMessage.tool_calls`
- Reasoning content in `AIMessage.additional_kwargs['reasoning_content']`
"""

from __future__ import annotations

import ast
import json
import logging
from collections.abc import AsyncIterator, Callable, Iterator, Mapping, Sequence
from operator import itemgetter
from typing import Any, Literal, cast
from uuid import uuid4

from langchain_core.callbacks import CallbackManagerForLLMRun
from langchain_core.callbacks.manager import AsyncCallbackManagerForLLMRun
from langchain_core.exceptions import OutputParserException
from langchain_core.language_models import LanguageModelInput
from langchain_core.language_models.chat_models import BaseChatModel, LangSmithParams
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    BaseMessage,
    ChatMessage,
    HumanMessage,
    SystemMessage,
    ToolCall,
    ToolMessage,
    is_data_content_block,
)
from langchain_core.messages import content as types
from langchain_core.messages.ai import UsageMetadata
from langchain_core.messages.tool import tool_call
from langchain_core.output_parsers import (
    JsonOutputKeyToolsParser,
    JsonOutputParser,
    PydanticOutputParser,
    PydanticToolsParser,
)
from langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult
from langchain_core.runnables import Runnable, RunnableMap, RunnablePassthrough
from langchain_core.tools import BaseTool
from langchain_core.utils.function_calling import (
    convert_to_json_schema,
    convert_to_openai_tool,
)
from langchain_core.utils.pydantic import TypeBaseModel, is_basemodel_subclass
from ollama import AsyncClient, Client, Message
from pydantic import BaseModel, PrivateAttr, model_validator
from pydantic.json_schema import JsonSchemaValue
from pydantic.v1 import BaseModel as BaseModelV1
from typing_extensions import Self, is_typeddict

from langchain_ollama._compat import _convert_from_v1_to_ollama

from ._utils import merge_auth_headers, parse_url_with_auth, validate_model

log = logging.getLogger(__name__)


def _get_usage_metadata_from_generation_info(
    generation_info: Mapping[str, Any] | None,
) -> UsageMetadata | None:
    """Get usage metadata from Ollama generation info mapping."""
    if generation_info is None:
        return None
    input_tokens: int | None = generation_info.get("prompt_eval_count")
    output_tokens: int | None = generation_info.get("eval_count")
    if input_tokens is not None and output_tokens is not None:
        return UsageMetadata(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
        )
    return None


def _parse_json_string(
    json_string: str,
    *,
    raw_tool_call: dict[str, Any],
    skip: bool,
) -> Any:
    """Attempt to parse a JSON string for tool calling.

    It first tries to use the standard `json.loads`. If that fails, it falls
    back to `ast.literal_eval` to safely parse Python literals, which is more
    robust against models using single quotes or containing apostrophes.

    Args:
        json_string: JSON string to parse.
        raw_tool_call: Raw tool call to include in error message.
        skip: Whether to ignore parsing errors and return the value anyways.

    Returns:
        The parsed JSON string or Python literal.

    Raises:
        OutputParserException: If the string is invalid and `skip=False`.
    """
    try:
        return json.loads(json_string)
    except json.JSONDecodeError:
        try:
            # Use ast.literal_eval to safely parse Python-style dicts
            # (e.g. with single quotes)
            return ast.literal_eval(json_string)
        except (SyntaxError, ValueError) as e:
            # If both fail, and we're not skipping, raise an informative error.
            if skip:
                return json_string
            msg = (
                f"Function {raw_tool_call['function']['name']} arguments:\n\n"
                f"{raw_tool_call['function']['arguments']}"
                "\n\nare not valid JSON or a Python literal. "
                f"Received error: {e}"
            )
            raise OutputParserException(msg) from e
    except TypeError as e:
        if skip:
            return json_string
        msg = (
            f"Function {raw_tool_call['function']['name']} arguments:\n\n"
            f"{raw_tool_call['function']['arguments']}\n\nare not a string or a "
            f"dictionary. Received TypeError {e}"
        )
        raise OutputParserException(msg) from e


def _parse_arguments_from_tool_call(
    raw_tool_call: dict[str, Any],
) -> dict[str, Any] | None:
    """Parse arguments by trying to parse any shallowly nested string-encoded JSON.

    Band-aid fix for issue in Ollama with inconsistent tool call argument structure.
    Should be removed/changed if fixed upstream.

    See https://github.com/ollama/ollama/issues/6155
    """
    if "function" not in raw_tool_call:
        return None
    function_name = raw_tool_call["function"]["name"]
    arguments = raw_tool_call["function"]["arguments"]
    parsed_arguments: dict = {}
    if isinstance(arguments, dict):
        for key, value in arguments.items():
            # Filter out metadata fields like 'functionName' that echo function name
            if key == "functionName" and value == function_name:
                continue
            if isinstance(value, str):
                parsed_value = _parse_json_string(
                    value, skip=True, raw_tool_call=raw_tool_call
                )
                if isinstance(parsed_value, (dict, list)):
                    parsed_arguments[key] = parsed_value
                else:
                    parsed_arguments[key] = value
            else:
                parsed_arguments[key] = value
    else:
        parsed_arguments = _parse_json_string(
            arguments, skip=False, raw_tool_call=raw_tool_call
        )
    return parsed_arguments


def _get_tool_calls_from_response(
    response: Mapping[str, Any],
) -> list[ToolCall]:
    """Get tool calls from Ollama response."""
    tool_calls = []
    if "message" in response and (
        raw_tool_calls := response["message"].get("tool_calls")
    ):
        tool_calls.extend(
            [
                tool_call(
                    id=str(uuid4()),
                    name=tc["function"]["name"],
                    args=_parse_arguments_from_tool_call(tc) or {},
                )
                for tc in raw_tool_calls
            ]
        )
    return tool_calls


def _lc_tool_call_to_openai_tool_call(tool_call_: ToolCall) -> dict:
    """Convert a LangChain tool call to an OpenAI tool call format."""
    return {
        "type": "function",
        "id": tool_call_["id"],
        "function": {
            "name": tool_call_["name"],
            "arguments": tool_call_["args"],
        },
    }


def _get_image_from_data_content_block(block: dict) -> str:
    """Format standard data content block to format expected by Ollama."""
    if block["type"] == "image":
        if block.get("source_type") == "base64":
            # v0 style
            return block["data"]
        if block.get("base64"):
            # v1 content blocks
            return block["base64"]
        error_message = "Image data only supported through in-line base64 format."
        raise ValueError(error_message)

    error_message = f"Blocks of type {block['type']} not supported."
    raise ValueError(error_message)


def _is_pydantic_class(obj: Any) -> bool:
    return isinstance(obj, type) and is_basemodel_subclass(obj)


class ChatOllama(BaseChatModel):
    r"""Ollama chat model integration.

    ???+ note "Setup"

        Install `langchain-ollama` and download any models you want to use from ollama.

        ```bash
        ollama pull gpt-oss:20b
        pip install -U langchain-ollama
        ```

    Key init args — completion params:
        model: str
            Name of Ollama model to use.
        reasoning: bool | None
            Controls the reasoning/thinking mode for
            [supported models](https://ollama.com/search?c=thinking).

            - `True`: Enables reasoning mode. The model's reasoning process will be
                captured and returned separately in the `additional_kwargs` of the
                response message, under `reasoning_content`. The main response
                content will not include the reasoning tags.
            - `False`: Disables reasoning mode. The model will not perform any reasoning,
                and the response will not include any reasoning content.
            - `None` (Default): The model will use its default reasoning behavior. Note
                however, if the model's default behavior *is* to perform reasoning, think tags
                (`<think>` and `</think>`) will be present within the main response content
                unless you set `reasoning` to `True`.
        temperature: float
            Sampling temperature. Ranges from `0.0` to `1.0`.
        num_predict: int | None
            Max number of tokens to generate.

    See full list of supported init args and their descriptions in the params section.

    Instantiate:
        ```python
        from langchain_ollama import ChatOllama

        model = ChatOllama(
            model="gpt-oss:20b",
            validate_model_on_init=True,
            temperature=0.8,
            num_predict=256,
            # other params ...
        )
        ```

    Invoke:
        ```python
        messages = [
            ("system", "You are a helpful translator. Translate the user sentence to French."),
            ("human", "I love programming."),
        ]
        model.invoke(messages)
        ```

        ```python
        AIMessage(content='J'adore le programmation. (Note: "programming" can also refer to the act of writing code, so if you meant that, I could translate it as "J'adore programmer". But since you didn\'t specify, I assumed you were talking about the activity itself, which is what "le programmation" usually refers to.)', response_metadata={'model': 'llama3', 'created_at': '2024-07-04T03:37:50.182604Z', 'message': {'role': 'assistant', 'content': ''}, 'done_reason': 'stop', 'done': True, 'total_duration': 3576619666, 'load_duration': 788524916, 'prompt_eval_count': 32, 'prompt_eval_duration': 128125000, 'eval_count': 71, 'eval_duration': 2656556000}, id='run-ba48f958-6402-41a5-b461-5e250a4ebd36-0')
        ```

    Stream:
        ```python
        for chunk in model.stream("Return the words Hello World!"):
            print(chunk.text, end="")
        ```

        ```python
        content='Hello' id='run-327ff5ad-45c8-49fe-965c-0a93982e9be1'
        content=' World' id='run-327ff5ad-45c8-49fe-965c-0a93982e9be1'
        content='!' id='run-327ff5ad-45c8-49fe-965c-0a93982e9be1'
        content='' response_metadata={'model': 'llama3', 'created_at': '2024-07-04T03:39:42.274449Z', 'message': {'role': 'assistant', 'content': ''}, 'done_reason': 'stop', 'done': True, 'total_duration': 411875125, 'load_duration': 1898166, 'prompt_eval_count': 14, 'prompt_eval_duration': 297320000, 'eval_count': 4, 'eval_duration': 111099000} id='run-327ff5ad-45c8-49fe-965c-0a93982e9be1'

        ```

        ```python
        stream = model.stream(messages)
        full = next(stream)
        for chunk in stream:
            full += chunk
        full
        ```

        ```python
        AIMessageChunk(
            content='Je adore le programmation.(Note: "programmation" is the formal way to say "programming" in French, but informally, people might use the phrase "le développement logiciel" or simply "le code")',
            response_metadata={
                "model": "llama3",
                "created_at": "2024-07-04T03:38:54.933154Z",
                "message": {"role": "assistant", "content": ""},
                "done_reason": "stop",
                "done": True,
                "total_duration": 1977300042,
                "load_duration": 1345709,
                "prompt_eval_duration": 159343000,
                "eval_count": 47,
                "eval_duration": 1815123000,
            },
            id="run-3c81a3ed-3e79-4dd3-a796-04064d804890",
        )
        ```

    Async:
        ```python
        await model.ainvoke("Hello how are you!")
        ```

        ```python
        AIMessage(
            content="Hi there! I'm just an AI, so I don't have feelings or emotions like humans do. But I'm functioning properly and ready to help with any questions or tasks you may have! How can I assist you today?",
            response_metadata={
                "model": "llama3",
                "created_at": "2024-07-04T03:52:08.165478Z",
                "message": {"role": "assistant", "content": ""},
                "done_reason": "stop",
                "done": True,
                "total_duration": 2138492875,
                "load_duration": 1364000,
                "prompt_eval_count": 10,
                "prompt_eval_duration": 297081000,
                "eval_count": 47,
                "eval_duration": 1838524000,
            },
            id="run-29c510ae-49a4-4cdd-8f23-b972bfab1c49-0",
        )
        ```

        ```python
        async for chunk in model.astream("Say hello world!"):
            print(chunk.content)
        ```

        ```python
        HEL
        LO
        WORLD
        !
        ```

        ```python
        messages = [("human", "Say hello world!"), ("human", "Say goodbye world!")]
        await model.abatch(messages)
        ```

        ```python
        [
            AIMessage(
                content="HELLO, WORLD!",
                response_metadata={
                    "model": "llama3",
                    "created_at": "2024-07-04T03:55:07.315396Z",
                    "message": {"role": "assistant", "content": ""},
                    "done_reason": "stop",
                    "done": True,
                    "total_duration": 1696745458,
                    "load_duration": 1505000,
                    "prompt_eval_count": 8,
                    "prompt_eval_duration": 111627000,
                    "eval_count": 6,
                    "eval_duration": 185181000,
                },
                id="run-da6c7562-e25a-4a44-987a-2c83cd8c2686-0",
            ),
            AIMessage(
                content="It's been a blast chatting with you! Say goodbye to the world for me, and don't forget to come back and visit us again soon!",
                response_metadata={
                    "model": "llama3",
                    "created_at": "2024-07-04T03:55:07.018076Z",
                    "message": {"role": "assistant", "content": ""},
                    "done_reason": "stop",
                    "done": True,
                    "total_duration": 1399391083,
                    "load_duration": 1187417,
                    "prompt_eval_count": 20,
                    "prompt_eval_duration": 230349000,
                    "eval_count": 31,
                    "eval_duration": 1166047000,
                },
                id="run-96cad530-6f3e-4cf9-86b4-e0f8abba4cdb-0",
            ),
        ]
        ```

    JSON mode:
        ```python
        json_model = ChatOllama(format="json")
        json_model.invoke(
            "Return a query for the weather in a random location and time of day with two keys: location and time_of_day. "
            "Respond using JSON only."
        ).content
        ```

        ```python
        '{"location": "Pune, India", "time_of_day": "morning"}'
        ```

    Tool Calling:
        ```python
        from langchain_ollama import ChatOllama
        from pydantic import BaseModel, Field


        class Multiply(BaseModel):
            a: int = Field(..., description="First integer")
            b: int = Field(..., description="Second integer")


        ans = await chat.invoke("What is 45*67")
        ans.tool_calls
        ```

        ```python
        [
            {
                "name": "Multiply",
                "args": {"a": 45, "b": 67},
                "id": "420c3f3b-df10-4188-945f-eb3abdb40622",
                "type": "tool_call",
            }
        ]
        ```

    Thinking / Reasoning:
        You can enable reasoning mode for models that support it by setting
        the `reasoning` parameter to `True` in either the constructor or
        the `invoke`/`stream` methods. This will enable the model to think
        through the problem and return the reasoning process separately in the
        `additional_kwargs` of the response message, under `reasoning_content`.

        If `reasoning` is set to `None`, the model will use its default reasoning
        behavior, and any reasoning content will *not* be captured under the
        `reasoning_content` key, but will be present within the main response content
        as think tags (`<think>` and `</think>`).

        !!! note
            This feature is only available for [models that support reasoning](https://ollama.com/search?c=thinking).

        ```python
        from langchain_ollama import ChatOllama

        model = ChatOllama(
            model="deepseek-r1:8b",
            validate_model_on_init=True,
```

*(Showing first 500 of 1597 lines)*

## High-Level Overview

**File**: `libs/partners/ollama/langchain_ollama/chat_models.py`

This file contains 1,597 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `ast`
- `json`
- `logging`
- `collections.abc import AsyncIterator, Callable, Iterator, Mapping, Sequence`
- `operator import itemgetter`
- `typing import Any, Literal, cast`
- `uuid import uuid4`
- `langchain_core.callbacks import CallbackManagerForLLMRun`
- `langchain_core.callbacks.manager import AsyncCallbackManagerForLLMRun`
- `langchain_core.exceptions import OutputParserException`
- `langchain_core.language_models import LanguageModelInput`
- `langchain_core.language_models.chat_models import BaseChatModel, LangSmithParams`
- `langchain_core.messages import (`
- `langchain_core.messages import content as types`
- `langchain_core.messages.ai import UsageMetadata`
- `langchain_core.messages.tool import tool_call`
- `langchain_core.output_parsers import (`
- `langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult`
- `langchain_core.runnables import Runnable, RunnableMap, RunnablePassthrough`

*(10 more imports not shown)*

#### Classes

This file defines the following classes:

- `ChatOllama`

#### Functions

This file defines the following functions:

- `_get_usage_metadata_from_generation_info(
    generation_info: Mapping[str, Any] | None,
)`
- `_parse_json_string(
    json_string: str,
    *,
    raw_tool_call: dict[str, Any],
    skip: bool,
)`
- `_parse_arguments_from_tool_call(
    raw_tool_call: dict[str, Any],
)`
- `_get_tool_calls_from_response(
    response: Mapping[str, Any],
)`
- `_lc_tool_call_to_openai_tool_call(tool_call_: ToolCall)`
- `_get_image_from_data_content_block(block: dict)`
- `_is_pydantic_class(obj: Any)`

#### Documentation

This file contains 39 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/ollama/langchain_ollama/chat_models.py](../../../../libs/partners/ollama/langchain_ollama/chat_models.py)
- **Keyword Index**: [chat_models.py_kw.md](./chat_models.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

