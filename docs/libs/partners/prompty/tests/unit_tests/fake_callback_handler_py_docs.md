# Documentation: libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

## File Metadata
- **Path**: `libs/partners/prompty/tests/unit_tests/fake_callback_handler.py`
- **Type**: .py
- **Size**: 9217 bytes (9.00 KB)
- **Lines**: 398
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""A fake callback handler for testing purposes."""

from itertools import chain
from typing import Any
from uuid import UUID

from langchain_core.callbacks import AsyncCallbackHandler, BaseCallbackHandler
from langchain_core.messages import BaseMessage
from pydantic import BaseModel


class BaseFakeCallbackHandler(BaseModel):
    """Base fake callback handler for testing."""

    starts: int = 0
    ends: int = 0
    errors: int = 0
    text: int = 0
    ignore_llm_: bool = False
    ignore_chain_: bool = False
    ignore_agent_: bool = False
    ignore_retriever_: bool = False
    ignore_chat_model_: bool = False

    # to allow for similar callback handlers that are not technically equal
    fake_id: str | None = None

    # add finer-grained counters for easier debugging of failing tests
    chain_starts: int = 0
    chain_ends: int = 0
    llm_starts: int = 0
    llm_ends: int = 0
    llm_streams: int = 0
    tool_starts: int = 0
    tool_ends: int = 0
    agent_actions: int = 0
    agent_ends: int = 0
    chat_model_starts: int = 0
    retriever_starts: int = 0
    retriever_ends: int = 0
    retriever_errors: int = 0
    retries: int = 0

    input_prompts: list[str] = []


class BaseFakeCallbackHandlerMixin(BaseFakeCallbackHandler):
    """Base fake callback handler mixin for testing."""

    def on_llm_start_common(self) -> None:
        self.llm_starts += 1
        self.starts += 1

    def on_llm_end_common(self) -> None:
        self.llm_ends += 1
        self.ends += 1

    def on_llm_error_common(self) -> None:
        self.errors += 1

    def on_llm_new_token_common(self) -> None:
        self.llm_streams += 1

    def on_retry_common(self) -> None:
        self.retries += 1

    def on_chain_start_common(self) -> None:
        self.chain_starts += 1
        self.starts += 1

    def on_chain_end_common(self) -> None:
        self.chain_ends += 1
        self.ends += 1

    def on_chain_error_common(self) -> None:
        self.errors += 1

    def on_tool_start_common(self) -> None:
        self.tool_starts += 1
        self.starts += 1

    def on_tool_end_common(self) -> None:
        self.tool_ends += 1
        self.ends += 1

    def on_tool_error_common(self) -> None:
        self.errors += 1

    def on_agent_action_common(self) -> None:
        self.agent_actions += 1
        self.starts += 1

    def on_agent_finish_common(self) -> None:
        self.agent_ends += 1
        self.ends += 1

    def on_chat_model_start_common(self) -> None:
        self.chat_model_starts += 1
        self.starts += 1

    def on_text_common(self) -> None:
        self.text += 1

    def on_retriever_start_common(self) -> None:
        self.starts += 1
        self.retriever_starts += 1

    def on_retriever_end_common(self) -> None:
        self.ends += 1
        self.retriever_ends += 1

    def on_retriever_error_common(self) -> None:
        self.errors += 1
        self.retriever_errors += 1


class FakeCallbackHandler(BaseCallbackHandler, BaseFakeCallbackHandlerMixin):
    """Fake callback handler for testing."""

    def __init__(self) -> None:
        super().__init__()
        self.input_prompts = []

    @property
    def ignore_llm(self) -> bool:
        """Whether to ignore LLM callbacks."""
        return self.ignore_llm_

    @property
    def ignore_chain(self) -> bool:
        """Whether to ignore chain callbacks."""
        return self.ignore_chain_

    @property
    def ignore_agent(self) -> bool:
        """Whether to ignore agent callbacks."""
        return self.ignore_agent_

    @property
    def ignore_retriever(self) -> bool:
        """Whether to ignore retriever callbacks."""
        return self.ignore_retriever_

    def on_llm_start(
        self, serialized: dict[str, Any], prompts: list[str], **kwargs: Any
    ) -> Any:
        self.input_prompts = prompts
        self.on_llm_start_common()

    def on_llm_new_token(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_llm_new_token_common()

    def on_llm_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_llm_end_common()

    def on_llm_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_llm_error_common()

    def on_retry(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retry_common()

    def on_chain_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_chain_start_common()

    def on_chain_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_chain_end_common()

    def on_chain_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_chain_error_common()

    def on_tool_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_tool_start_common()

    def on_tool_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_tool_end_common()

    def on_tool_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_tool_error_common()

    def on_agent_action(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_agent_action_common()

    def on_agent_finish(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_agent_finish_common()

    def on_text(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_text_common()

    def on_retriever_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retriever_start_common()

    def on_retriever_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retriever_end_common()

    def on_retriever_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retriever_error_common()

    # Overriding since BaseModel has __deepcopy__ method as well
    def __deepcopy__(self, memo: dict) -> "FakeCallbackHandler":  # type: ignore
        return self


class FakeCallbackHandlerWithChatStart(FakeCallbackHandler):
    def on_chat_model_start(
        self,
        serialized: dict[str, Any],
        messages: list[list[BaseMessage]],
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        assert all(isinstance(m, BaseMessage) for m in chain(*messages))
        self.on_chat_model_start_common()


class FakeAsyncCallbackHandler(AsyncCallbackHandler, BaseFakeCallbackHandlerMixin):
    """Fake async callback handler for testing."""

    @property
    def ignore_llm(self) -> bool:
        """Whether to ignore LLM callbacks."""
        return self.ignore_llm_

    @property
    def ignore_chain(self) -> bool:
        """Whether to ignore chain callbacks."""
        return self.ignore_chain_

    @property
    def ignore_agent(self) -> bool:
        """Whether to ignore agent callbacks."""
        return self.ignore_agent_

    async def on_retry(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retry_common()

    async def on_llm_start(
        self, serialized: dict[str, Any], prompts: list[str], **kwargs: Any
    ) -> None:
        self.on_llm_start_common()

    async def on_llm_new_token(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_llm_new_token_common()

    async def on_llm_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_llm_end_common()

    async def on_llm_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_llm_error_common()

    async def on_chain_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_chain_start_common()

    async def on_chain_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_chain_end_common()

    async def on_chain_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_chain_error_common()

    async def on_tool_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_tool_start_common()

    async def on_tool_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_tool_end_common()

    async def on_tool_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_tool_error_common()

    async def on_agent_action(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_agent_action_common()

    async def on_agent_finish(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_agent_finish_common()

    async def on_text(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_text_common()

    # Overriding since BaseModel has __deepcopy__ method as well
    def __deepcopy__(self, memo: dict) -> "FakeAsyncCallbackHandler":  # type: ignore
        return self

```

---

## High-Level Overview

**Module Description:**
A fake callback handler for testing purposes.

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 5 class definitions
- **Functions**: 46 function definitions

---

## Detailed Walkthrough

### Classes

#### `BaseFakeCallbackHandler` (line 12)

Base fake callback handler for testing.

#### `BaseFakeCallbackHandlerMixin` (line 47)

Base fake callback handler mixin for testing.

**Methods**: `on_llm_start_common`, `on_llm_end_common`, `on_llm_error_common`, `on_llm_new_token_common`, `on_retry_common`, `on_chain_start_common`, `on_chain_end_common`, `on_chain_error_common`, `on_tool_start_common`, `on_tool_end_common`, `on_tool_error_common`, `on_agent_action_common`, `on_agent_finish_common`, `on_chat_model_start_common`, `on_text_common`, `on_retriever_start_common`, `on_retriever_end_common`, `on_retriever_error_common`

#### `FakeCallbackHandler` (line 117)

Fake callback handler for testing.

**Methods**: `__init__`, `ignore_llm`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `on_llm_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_retry`, `on_chain_start`, `on_chain_end`, `on_chain_error`, `on_tool_start`, `on_tool_end`, `on_tool_error`, `on_agent_action`, `on_agent_finish`, `on_text`, `on_retriever_start`, `on_retriever_end`, `on_retriever_error`, `__deepcopy__`

#### `FakeCallbackHandlerWithChatStart` (line 267)

**Methods**: `on_chat_model_start`

#### `FakeAsyncCallbackHandler` (line 281)

Fake async callback handler for testing.

**Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `__deepcopy__`

### Functions

#### `on_llm_start_common(self)` (line 50)

#### `on_llm_end_common(self)` (line 54)

#### `on_llm_error_common(self)` (line 58)

#### `on_llm_new_token_common(self)` (line 61)

#### `on_retry_common(self)` (line 64)

#### `on_chain_start_common(self)` (line 67)

#### `on_chain_end_common(self)` (line 71)

#### `on_chain_error_common(self)` (line 75)

#### `on_tool_start_common(self)` (line 78)

#### `on_tool_end_common(self)` (line 82)

#### `on_tool_error_common(self)` (line 86)

#### `on_agent_action_common(self)` (line 89)

#### `on_agent_finish_common(self)` (line 93)

#### `on_chat_model_start_common(self)` (line 97)

#### `on_text_common(self)` (line 101)

#### `on_retriever_start_common(self)` (line 104)

#### `on_retriever_end_common(self)` (line 108)

#### `on_retriever_error_common(self)` (line 112)

#### `__init__(self)` (line 120)

#### `ignore_llm(self)` (line 125)

Whether to ignore LLM callbacks.

#### `ignore_chain(self)` (line 130)

Whether to ignore chain callbacks.

#### `ignore_agent(self)` (line 135)

Whether to ignore agent callbacks.

#### `ignore_retriever(self)` (line 140)

Whether to ignore retriever callbacks.

#### `on_llm_start(self, serialized, prompts)` (line 144)

#### `on_llm_new_token(self)` (line 150)

#### `on_llm_end(self)` (line 157)

#### `on_llm_error(self)` (line 164)

#### `on_retry(self)` (line 171)

#### `on_chain_start(self)` (line 178)

#### `on_chain_end(self)` (line 185)

#### `on_chain_error(self)` (line 192)

#### `on_tool_start(self)` (line 199)

#### `on_tool_end(self)` (line 206)

#### `on_tool_error(self)` (line 213)

#### `on_agent_action(self)` (line 220)

#### `on_agent_finish(self)` (line 227)

#### `on_text(self)` (line 234)

#### `on_retriever_start(self)` (line 241)

#### `on_retriever_end(self)` (line 248)

#### `on_retriever_error(self)` (line 255)

#### `__deepcopy__(self, memo)` (line 263)

#### `on_chat_model_start(self, serialized, messages)` (line 268)

#### `ignore_llm(self)` (line 285)

Whether to ignore LLM callbacks.

#### `ignore_chain(self)` (line 290)

Whether to ignore chain callbacks.

#### `ignore_agent(self)` (line 295)

Whether to ignore agent callbacks.

#### `__deepcopy__(self, memo)` (line 396)

### Dependencies

**Imported modules:**
- `itertools.chain`
- `langchain_core.callbacks.AsyncCallbackHandler`
- `langchain_core.callbacks.BaseCallbackHandler`
- `langchain_core.messages.BaseMessage`
- `pydantic.BaseModel`
- `typing.Any`
- `uuid.UUID`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/prompty/tests/unit_tests/fake_callback_handler_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
