# File Documentation: libs/partners/groq/langchain_groq/chat_models.py

## File Metadata

- **Path**: `libs/partners/groq/langchain_groq/chat_models.py`
- **Filename**: `chat_models.py`
- **Extension**: `.py`
- **Size**: 60,657 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/groq/langchain_groq/chat_models.py`.

## Original Source

```py
"""Groq Chat wrapper."""

from __future__ import annotations

import json
import warnings
from collections.abc import AsyncIterator, Callable, Iterator, Mapping, Sequence
from operator import itemgetter
from typing import Any, Literal, cast

from langchain_core.callbacks import (
    AsyncCallbackManagerForLLMRun,
    CallbackManagerForLLMRun,
)
from langchain_core.language_models import LanguageModelInput
from langchain_core.language_models.chat_models import (
    BaseChatModel,
    LangSmithParams,
    agenerate_from_stream,
    generate_from_stream,
)
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    BaseMessage,
    BaseMessageChunk,
    ChatMessage,
    ChatMessageChunk,
    FunctionMessage,
    FunctionMessageChunk,
    HumanMessage,
    HumanMessageChunk,
    InvalidToolCall,
    SystemMessage,
    SystemMessageChunk,
    ToolCall,
    ToolMessage,
    ToolMessageChunk,
)
from langchain_core.messages.ai import (
    InputTokenDetails,
    OutputTokenDetails,
    UsageMetadata,
)
from langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser
from langchain_core.output_parsers.base import OutputParserLike
from langchain_core.output_parsers.openai_tools import (
    JsonOutputKeyToolsParser,
    PydanticToolsParser,
    make_invalid_tool_call,
    parse_tool_call,
)
from langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult
from langchain_core.runnables import Runnable, RunnableMap, RunnablePassthrough
from langchain_core.tools import BaseTool
from langchain_core.utils import from_env, get_pydantic_field_names, secret_from_env
from langchain_core.utils.function_calling import (
    convert_to_json_schema,
    convert_to_openai_tool,
)
from langchain_core.utils.pydantic import is_basemodel_subclass
from pydantic import BaseModel, ConfigDict, Field, SecretStr, model_validator
from typing_extensions import Self

from langchain_groq._compat import _convert_from_v1_to_groq
from langchain_groq.version import __version__


class ChatGroq(BaseChatModel):
    r"""Groq Chat large language models API.

    To use, you should have the
    environment variable `GROQ_API_KEY` set with your API key.

    Any parameters that are valid to be passed to the groq.create call
    can be passed in, even if not explicitly saved on this class.

    Setup:
        Install `langchain-groq` and set environment variable
        `GROQ_API_KEY`.

        ```bash
        pip install -U langchain-groq
        export GROQ_API_KEY="your-api-key"
        ```

    Key init args — completion params:
        model:
            Name of Groq model to use, e.g. `llama-3.1-8b-instant`.
        temperature:
            Sampling temperature. Ranges from `0.0` to `1.0`.
        max_tokens:
            Max number of tokens to generate.
        reasoning_format:
            The format for reasoning output. Groq will default to `raw` if left
            undefined.

            - `'parsed'`: Separates reasoning into a dedicated field while keeping the
                response concise. Reasoning will be returned in the
                `additional_kwargs.reasoning_content` field of the response.
            - `'raw'`: Includes reasoning within think tags (e.g.
                `<think>{reasoning_content}</think>`).
            - `'hidden'`: Returns only the final answer content. Note: this only
                suppresses reasoning content in the response; the model will still perform
                reasoning unless overridden in `reasoning_effort`.

            See the [Groq documentation](https://console.groq.com/docs/reasoning#reasoning)
            for more details and a list of supported models.
        model_kwargs:
            Holds any model parameters valid for create call not
            explicitly specified.

    Key init args — client params:
        timeout:
            Timeout for requests.
        max_retries:
            Max number of retries.
        api_key:
            Groq API key. If not passed in will be read from env var `GROQ_API_KEY`.
        base_url:
            Base URL path for API requests, leave blank if not using a proxy
            or service emulator.
        custom_get_token_ids:
            Optional encoder to use for counting tokens.

    See full list of supported init args and their descriptions in the params
    section.

    Instantiate:
        ```python
        from langchain_groq import ChatGroq

        model = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.0,
            max_retries=2,
            # other params...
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
        AIMessage(content='The English sentence "I love programming" can
        be translated to French as "J\'aime programmer". The word
        "programming" is translated as "programmer" in French.',
        response_metadata={'token_usage': {'completion_tokens': 38,
        'prompt_tokens': 28, 'total_tokens': 66, 'completion_time':
        0.057975474, 'prompt_time': 0.005366091, 'queue_time': None,
        'total_time': 0.063341565}, 'model_name': 'llama-3.1-8b-instant',
        'system_fingerprint': 'fp_c5f20b5bb1', 'finish_reason': 'stop',
        'logprobs': None}, id='run-ecc71d70-e10c-4b69-8b8c-b8027d95d4b8-0')
        ```

    Stream:
        ```python
        # Streaming `text` for each content chunk received
        for chunk in model.stream(messages):
            print(chunk.text, end="")
        ```

        ```python
        content='' id='run-4e9f926b-73f5-483b-8ef5-09533d925853'
        content='The' id='run-4e9f926b-73f5-483b-8ef5-09533d925853'
        content=' English' id='run-4e9f926b-73f5-483b-8ef5-09533d925853'
        content=' sentence' id='run-4e9f926b-73f5-483b-8ef5-09533d925853'
        ...
        content=' program' id='run-4e9f926b-73f5-483b-8ef5-09533d925853'
        content='".' id='run-4e9f926b-73f5-483b-8ef5-09533d925853'
        content='' response_metadata={'finish_reason': 'stop'}
        id='run-4e9f926b-73f5-483b-8ef5-09533d925853
        ```

        ```python
        # Reconstructing a full response
        stream = model.stream(messages)
        full = next(stream)
        for chunk in stream:
            full += chunk
        full
        ```

        ```python
        AIMessageChunk(content='The English sentence "I love programming"
        can be translated to French as "J\'aime programmer". Here\'s the
        breakdown of the sentence: "J\'aime" is the French equivalent of "
        I love", and "programmer" is the French infinitive for "to program".
        So, the literal translation is "I love to program". However, in
        English we often omit the "to" when talking about activities we
        love, and the same applies to French. Therefore, "J\'aime
        programmer" is the correct and natural way to express "I love
        programming" in French.', response_metadata={'finish_reason':
        'stop'}, id='run-a3c35ac4-0750-4d08-ac55-bfc63805de76')
        ```

    Async:
        ```python
        await model.ainvoke(messages)
        ```

        ```python
        AIMessage(content='The English sentence "I love programming" can
        be translated to French as "J\'aime programmer". The word
        "programming" is translated as "programmer" in French. I hope
        this helps! Let me know if you have any other questions.',
        response_metadata={'token_usage': {'completion_tokens': 53,
        'prompt_tokens': 28, 'total_tokens': 81, 'completion_time':
        0.083623752, 'prompt_time': 0.007365126, 'queue_time': None,
        'total_time': 0.090988878}, 'model_name': 'llama-3.1-8b-instant',
        'system_fingerprint': 'fp_c5f20b5bb1', 'finish_reason': 'stop',
        'logprobs': None}, id='run-897f3391-1bea-42e2-82e0-686e2367bcf8-0')
        ```

    Tool calling:
        ```python
        from pydantic import BaseModel, Field


        class GetWeather(BaseModel):
            '''Get the current weather in a given location'''

            location: str = Field(..., description="The city and state, e.g. San Francisco, CA")


        class GetPopulation(BaseModel):
            '''Get the current population in a given location'''

            location: str = Field(..., description="The city and state, e.g. San Francisco, CA")


        model_with_tools = model.bind_tools([GetWeather, GetPopulation])
        ai_msg = model_with_tools.invoke("What is the population of NY?")
        ai_msg.tool_calls
        ```

        ```python
        [
            {
                "name": "GetPopulation",
                "args": {"location": "NY"},
                "id": "call_bb8d",
            }
        ]
        ```

        See `ChatGroq.bind_tools()` method for more.

    Structured output:
        ```python
        from typing import Optional

        from pydantic import BaseModel, Field


        class Joke(BaseModel):
            '''Joke to tell user.'''

            setup: str = Field(description="The setup of the joke")
            punchline: str = Field(description="The punchline to the joke")
            rating: int | None = Field(description="How funny the joke is, from 1 to 10")


        structured_model = model.with_structured_output(Joke)
        structured_model.invoke("Tell me a joke about cats")
        ```

        ```python
        Joke(
            setup="Why don't cats play poker in the jungle?",
            punchline="Too many cheetahs!",
            rating=None,
        )
        ```

        See `ChatGroq.with_structured_output()` for more.

    Response metadata:
        ```python
        ai_msg = model.invoke(messages)
        ai_msg.response_metadata
        ```

        ```python
        {
            "token_usage": {
                "completion_tokens": 70,
                "prompt_tokens": 28,
                "total_tokens": 98,
                "completion_time": 0.111956391,
                "prompt_time": 0.007518279,
                "queue_time": None,
                "total_time": 0.11947467,
            },
            "model_name": "llama-3.1-8b-instant",
            "system_fingerprint": "fp_c5f20b5bb1",
            "finish_reason": "stop",
            "logprobs": None,
        }
        ```
    """  # noqa: E501

    client: Any = Field(default=None, exclude=True)

    async_client: Any = Field(default=None, exclude=True)

    model_name: str = Field(alias="model")
    """Model name to use."""

    temperature: float = 0.7
    """What sampling temperature to use."""

    stop: list[str] | str | None = Field(default=None, alias="stop_sequences")
    """Default stop sequences."""

    reasoning_format: Literal["parsed", "raw", "hidden"] | None = Field(default=None)
    """The format for reasoning output. Groq will default to raw if left undefined.

    - `'parsed'`: Separates reasoning into a dedicated field while keeping the
        response concise. Reasoning will be returned in the
        `additional_kwargs.reasoning_content` field of the response.
    - `'raw'`: Includes reasoning within think tags (e.g.
        `<think>{reasoning_content}</think>`).
    - `'hidden'`: Returns only the final answer content. Note: this only suppresses
        reasoning content in the response; the model will still perform reasoning unless
        overridden in `reasoning_effort`.

    See the [Groq documentation](https://console.groq.com/docs/reasoning#reasoning)
    for more details and a list of supported models.
    """

    reasoning_effort: str | None = Field(default=None)
    """The level of effort the model will put into reasoning. Groq will default to
    enabling reasoning if left undefined.

    See the [Groq documentation](https://console.groq.com/docs/reasoning#options-for-reasoning-effort)
    for more details and a list of options and models that support setting a reasoning
    effort.
    """

    model_kwargs: dict[str, Any] = Field(default_factory=dict)
    """Holds any model parameters valid for `create` call not explicitly specified."""

    groq_api_key: SecretStr | None = Field(
        alias="api_key", default_factory=secret_from_env("GROQ_API_KEY", default=None)
    )
    """Automatically inferred from env var `GROQ_API_KEY` if not provided."""

    groq_api_base: str | None = Field(
        alias="base_url", default_factory=from_env("GROQ_API_BASE", default=None)
    )
    """Base URL path for API requests. Leave blank if not using a proxy or service
    emulator.
    """

    # to support explicit proxy for Groq
    groq_proxy: str | None = Field(default_factory=from_env("GROQ_PROXY", default=None))

    request_timeout: float | tuple[float, float] | Any | None = Field(
        default=None, alias="timeout"
    )
    """Timeout for requests to Groq completion API. Can be float, `httpx.Timeout` or
    `None`.
    """

    max_retries: int = 2
    """Maximum number of retries to make when generating."""

    streaming: bool = False
    """Whether to stream the results or not."""

    n: int = 1
    """Number of chat completions to generate for each prompt."""

    max_tokens: int | None = None
    """Maximum number of tokens to generate."""

    service_tier: Literal["on_demand", "flex", "auto"] = Field(default="on_demand")
    """Optional parameter that you can include to specify the service tier you'd like to
    use for requests.

    - `'on_demand'`: Default.
    - `'flex'`: On-demand processing when capacity is available, with rapid timeouts
        if resources are constrained. Provides balance between performance and
        reliability for workloads that don't require guaranteed processing.
    - `'auto'`: Uses on-demand rate limits, then falls back to `'flex'` if those
        limits are exceeded

    See the [Groq documentation](https://console.groq.com/docs/flex-processing) for more
    details and a list of service tiers and descriptions.
    """

    default_headers: Mapping[str, str] | None = None

    default_query: Mapping[str, object] | None = None

    # Configure a custom httpx client. See the
    # [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
    http_client: Any | None = None
    """Optional `httpx.Client`."""

    http_async_client: Any | None = None
    """Optional `httpx.AsyncClient`. Only used for async invocations. Must specify
        `http_client` as well if you'd like a custom client for sync invocations."""

    model_config = ConfigDict(
        populate_by_name=True,
    )

    @model_validator(mode="before")
    @classmethod
    def build_extra(cls, values: dict[str, Any]) -> Any:
        """Build extra kwargs from additional params that were passed in."""
        all_required_field_names = get_pydantic_field_names(cls)
        extra = values.get("model_kwargs", {})
        for field_name in list(values):
            if field_name in extra:
                msg = f"Found {field_name} supplied twice."
                raise ValueError(msg)
            if field_name not in all_required_field_names:
                warnings.warn(
                    f"""WARNING! {field_name} is not default parameter.
                    {field_name} was transferred to model_kwargs.
                    Please confirm that {field_name} is what you intended.""",
                    stacklevel=2,
                )
                extra[field_name] = values.pop(field_name)

        invalid_model_kwargs = all_required_field_names.intersection(extra.keys())
        if invalid_model_kwargs:
            msg = (
                f"Parameters {invalid_model_kwargs} should be specified explicitly. "
                f"Instead they were passed in as part of `model_kwargs` parameter."
            )
            raise ValueError(msg)

        values["model_kwargs"] = extra
        return values

    @model_validator(mode="after")
    def validate_environment(self) -> Self:
        """Validate that api key and python package exists in environment."""
        if self.n < 1:
            msg = "n must be at least 1."
            raise ValueError(msg)
        if self.n > 1 and self.streaming:
            msg = "n must be 1 when streaming."
            raise ValueError(msg)
        if self.temperature == 0:
            self.temperature = 1e-8

        default_headers = {"User-Agent": f"langchain/{__version__}"} | dict(
            self.default_headers or {}
        )

        client_params: dict[str, Any] = {
            "api_key": (
                self.groq_api_key.get_secret_value() if self.groq_api_key else None
            ),
            "base_url": self.groq_api_base,
            "timeout": self.request_timeout,
            "max_retries": self.max_retries,
            "default_headers": default_headers,
            "default_query": self.default_query,
        }

        try:
            import groq  # noqa: PLC0415

            sync_specific: dict[str, Any] = {"http_client": self.http_client}
            if not self.client:
                self.client = groq.Groq(
                    **client_params, **sync_specific
                ).chat.completions
            if not self.async_client:
                async_specific: dict[str, Any] = {"http_client": self.http_async_client}
                self.async_client = groq.AsyncGroq(
                    **client_params, **async_specific
                ).chat.completions
        except ImportError as exc:
            msg = (
                "Could not import groq python package. "
                "Please install it with `pip install groq`."
            )
            raise ImportError(msg) from exc
        return self

    #
    # Serializable class method overrides
    #
    @property
    def lc_secrets(self) -> dict[str, str]:
        """Mapping of secret environment variables."""
        return {"groq_api_key": "GROQ_API_KEY"}

```

*(Showing first 500 of 1515 lines)*

## High-Level Overview

**File**: `libs/partners/groq/langchain_groq/chat_models.py`

This file contains 1,515 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `json`
- `warnings`
- `collections.abc import AsyncIterator, Callable, Iterator, Mapping, Sequence`
- `operator import itemgetter`
- `typing import Any, Literal, cast`
- `langchain_core.callbacks import (`
- `langchain_core.language_models import LanguageModelInput`
- `langchain_core.language_models.chat_models import (`
- `langchain_core.messages import (`
- `langchain_core.messages.ai import (`
- `langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser`
- `langchain_core.output_parsers.base import OutputParserLike`
- `langchain_core.output_parsers.openai_tools import (`
- `langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult`
- `langchain_core.runnables import Runnable, RunnableMap, RunnablePassthrough`
- `langchain_core.tools import BaseTool`
- `langchain_core.utils import from_env, get_pydantic_field_names, secret_from_env`
- `langchain_core.utils.function_calling import (`
- `langchain_core.utils.pydantic import is_basemodel_subclass`

*(4 more imports not shown)*

#### Classes

This file defines the following classes:

- `ChatGroq`

#### Functions

This file defines the following functions:

- `_is_pydantic_class(obj: Any)`
- `_convert_message_to_dict(message: BaseMessage)`
- `_convert_chunk_to_message_chunk(
    chunk: Mapping[str, Any], default_class: type[BaseMessageChunk]
)`
- `_convert_dict_to_message(_dict: Mapping[str, Any])`
- `_lc_tool_call_to_groq_tool_call(tool_call: ToolCall)`
- `_lc_invalid_tool_call_to_groq_tool_call(
    invalid_tool_call: InvalidToolCall,
)`
- `_create_usage_metadata(groq_token_usage: dict)`

#### Documentation

This file contains 28 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/groq/langchain_groq/chat_models.py](../../../../libs/partners/groq/langchain_groq/chat_models.py)
- **Keyword Index**: [chat_models.py_kw.md](./chat_models.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

