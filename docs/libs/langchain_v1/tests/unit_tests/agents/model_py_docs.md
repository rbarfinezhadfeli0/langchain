# Documentation: libs/langchain_v1/tests/unit_tests/agents/model.py

## File Metadata
- **Path**: `libs/langchain_v1/tests/unit_tests/agents/model.py`
- **Type**: .py
- **Size**: 3757 bytes (3.67 KB)
- **Lines**: 111
- **Last Modified**: 1763196665.0

---

## Original Source

```py
import json
from collections.abc import Callable, Sequence
from dataclasses import asdict, is_dataclass
from typing import (
    Any,
    Generic,
    Literal,
    TypeVar,
    Union,
)

from langchain_core.callbacks import CallbackManagerForLLMRun
from langchain_core.language_models import BaseChatModel, LanguageModelInput
from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    ToolCall,
)
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.runnables import Runnable
from langchain_core.tools import BaseTool
from pydantic import BaseModel

StructuredResponseT = TypeVar("StructuredResponseT")


class FakeToolCallingModel(BaseChatModel, Generic[StructuredResponseT]):
    tool_calls: Union[list[list[ToolCall]], list[list[dict]]] | None = None
    structured_response: StructuredResponseT | None = None
    index: int = 0
    tool_style: Literal["openai", "anthropic"] = "openai"

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> ChatResult:
        """Top Level call"""
        is_native = kwargs.get("response_format")

        if self.tool_calls:
            if is_native:
                tool_calls = (
                    self.tool_calls[self.index] if self.index < len(self.tool_calls) else []
                )
            else:
                tool_calls = self.tool_calls[self.index % len(self.tool_calls)]
        else:
            tool_calls = []

        if is_native and not tool_calls:
            if isinstance(self.structured_response, BaseModel):
                content_obj = self.structured_response.model_dump()
            elif is_dataclass(self.structured_response):
                content_obj = asdict(self.structured_response)
            elif isinstance(self.structured_response, dict):
                content_obj = self.structured_response
            message = AIMessage(content=json.dumps(content_obj), id=str(self.index))
        else:
            messages_string = "-".join([m.content for m in messages])
            message = AIMessage(
                content=messages_string,
                id=str(self.index),
                tool_calls=tool_calls.copy(),
            )
        self.index += 1
        return ChatResult(generations=[ChatGeneration(message=message)])

    @property
    def _llm_type(self) -> str:
        return "fake-tool-call-model"

    def bind_tools(
        self,
        tools: Sequence[Union[dict[str, Any], type[BaseModel], Callable, BaseTool]],
        **kwargs: Any,
    ) -> Runnable[LanguageModelInput, BaseMessage]:
        if len(tools) == 0:
            msg = "Must provide at least one tool"
            raise ValueError(msg)

        tool_dicts = []
        for tool in tools:
            if isinstance(tool, dict):
                tool_dicts.append(tool)
                continue
            if not isinstance(tool, BaseTool):
                msg = "Only BaseTool and dict is supported by FakeToolCallingModel.bind_tools"
                raise TypeError(msg)

            # NOTE: this is a simplified tool spec for testing purposes only
            if self.tool_style == "openai":
                tool_dicts.append(
                    {
                        "type": "function",
                        "function": {
                            "name": tool.name,
                        },
                    }
                )
            elif self.tool_style == "anthropic":
                tool_dicts.append(
                    {
                        "name": tool.name,
                    }
                )

        return self.bind(tools=tool_dicts, **kwargs)

```

---

## High-Level Overview

**Module Description:**
Top Level call

**Summary:**
- **Imports**: 21 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Classes

#### `FakeToolCallingModel` (line 27)

**Methods**: `_generate`, `_llm_type`, `bind_tools`

### Functions

#### `_generate(self, messages, stop, run_manager)` (line 33)

Top Level call

#### `_llm_type(self)` (line 72)

#### `bind_tools(self, tools)` (line 75)

### Dependencies

**Imported modules:**
- `collections.abc.Callable`
- `collections.abc.Sequence`
- `dataclasses.asdict`
- `dataclasses.is_dataclass`
- `json`
- `langchain_core.callbacks.CallbackManagerForLLMRun`
- `langchain_core.language_models.BaseChatModel`
- `langchain_core.language_models.LanguageModelInput`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.BaseMessage`
- `langchain_core.messages.ToolCall`
- `langchain_core.outputs.ChatGeneration`
- `langchain_core.outputs.ChatResult`
- `langchain_core.runnables.Runnable`
- `langchain_core.tools.BaseTool`
- `pydantic.BaseModel`
- `typing.Any`
- `typing.Generic`
- `typing.Literal`
- `typing.TypeVar`
- `typing.Union`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain_v1/tests/unit_tests/agents/model_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
