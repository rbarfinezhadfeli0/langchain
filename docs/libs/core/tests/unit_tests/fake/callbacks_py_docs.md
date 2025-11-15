# Documentation: libs/core/tests/unit_tests/fake/callbacks.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/fake/callbacks.py`
- **Type**: .py
- **Size**: 9683 bytes (9.46 KB)
- **Lines**: 431
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""A fake callback handler for testing purposes."""

from itertools import chain
from typing import Any
from uuid import UUID

from pydantic import BaseModel
from typing_extensions import override

from langchain_core.callbacks.base import AsyncCallbackHandler, BaseCallbackHandler
from langchain_core.messages import BaseMessage


class BaseFakeCallbackHandler(BaseModel):
    """Base fake callback handler for testing."""

    starts: int = 0
    ends: int = 0
    errors: int = 0
    errors_args: list[Any] = []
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


class BaseFakeCallbackHandlerMixin(BaseFakeCallbackHandler):
    """Base fake callback handler mixin for testing."""

    def on_llm_start_common(self) -> None:
        self.llm_starts += 1
        self.starts += 1

    def on_llm_end_common(self) -> None:
        self.llm_ends += 1
        self.ends += 1

    def on_llm_error_common(self, *args: Any, **kwargs: Any) -> None:
        self.errors += 1
        self.errors_args.append({"args": args, "kwargs": kwargs})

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

    @override
    def on_llm_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_llm_start_common()

    @override
    def on_llm_new_token(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_llm_new_token_common()

    @override
    def on_llm_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_llm_end_common()

    @override
    def on_llm_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_llm_error_common(*args, **kwargs)

    @override
    def on_retry(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retry_common()

    @override
    def on_chain_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_chain_start_common()

    @override
    def on_chain_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_chain_end_common()

    @override
    def on_chain_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_chain_error_common()

    @override
    def on_tool_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_tool_start_common()

    @override
    def on_tool_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_tool_end_common()

    @override
    def on_tool_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_tool_error_common()

    @override
    def on_agent_action(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_agent_action_common()

    @override
    def on_agent_finish(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_agent_finish_common()

    @override
    def on_text(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_text_common()

    @override
    def on_retriever_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retriever_start_common()

    @override
    def on_retriever_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retriever_end_common()

    @override
    def on_retriever_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retriever_error_common()

    # Overriding since BaseModel has __deepcopy__ method as well
    def __deepcopy__(self, memo: dict) -> "FakeCallbackHandler":  # type: ignore[override]
        return self


class FakeCallbackHandlerWithChatStart(FakeCallbackHandler):
    @override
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

    @override
    async def on_retry(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        self.on_retry_common()

    @override
    async def on_llm_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_llm_start_common()

    @override
    async def on_llm_new_token(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_llm_new_token_common()

    @override
    async def on_llm_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_llm_end_common()

    @override
    async def on_llm_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_llm_error_common(*args, **kwargs)

    @override
    async def on_chain_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_chain_start_common()

    @override
    async def on_chain_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_chain_end_common()

    @override
    async def on_chain_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_chain_error_common()

    @override
    async def on_tool_start(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_tool_start_common()

    @override
    async def on_tool_end(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_tool_end_common()

    @override
    async def on_tool_error(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_tool_error_common()

    @override
    async def on_agent_action(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_agent_action_common()

    @override
    async def on_agent_finish(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_agent_finish_common()

    @override
    async def on_text(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.on_text_common()

    # Overriding since BaseModel has __deepcopy__ method as well
    def __deepcopy__(self, memo: dict) -> "FakeAsyncCallbackHandler":  # type: ignore[override]
        return self

```

---

## High-Level Overview

**Module Description:**
A fake callback handler for testing purposes.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 5 class definitions
- **Functions**: 45 function definitions

---

## Detailed Walkthrough

### Classes

#### `BaseFakeCallbackHandler` (line 14)

Base fake callback handler for testing.

#### `BaseFakeCallbackHandlerMixin` (line 48)

Base fake callback handler mixin for testing.

**Methods**: `on_llm_start_common`, `on_llm_end_common`, `on_llm_error_common`, `on_llm_new_token_common`, `on_retry_common`, `on_chain_start_common`, `on_chain_end_common`, `on_chain_error_common`, `on_tool_start_common`, `on_tool_end_common`, `on_tool_error_common`, `on_agent_action_common`, `on_agent_finish_common`, `on_chat_model_start_common`, `on_text_common`, `on_retriever_start_common`, `on_retriever_end_common`, `on_retriever_error_common`

#### `FakeCallbackHandler` (line 119)

Fake callback handler for testing.

**Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `on_llm_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_retry`, `on_chain_start`, `on_chain_end`, `on_chain_error`, `on_tool_start`, `on_tool_end`, `on_tool_error`, `on_agent_action`, `on_agent_finish`, `on_text`, `on_retriever_start`, `on_retriever_end`, `on_retriever_error`, `__deepcopy__`

#### `FakeCallbackHandlerWithChatStart` (line 283)

**Methods**: `on_chat_model_start`

#### `FakeAsyncCallbackHandler` (line 298)

Fake async callback handler for testing.

**Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `__deepcopy__`

### Functions

#### `on_llm_start_common(self)` (line 51)

#### `on_llm_end_common(self)` (line 55)

#### `on_llm_error_common(self)` (line 59)

#### `on_llm_new_token_common(self)` (line 63)

#### `on_retry_common(self)` (line 66)

#### `on_chain_start_common(self)` (line 69)

#### `on_chain_end_common(self)` (line 73)

#### `on_chain_error_common(self)` (line 77)

#### `on_tool_start_common(self)` (line 80)

#### `on_tool_end_common(self)` (line 84)

#### `on_tool_error_common(self)` (line 88)

#### `on_agent_action_common(self)` (line 91)

#### `on_agent_finish_common(self)` (line 95)

#### `on_chat_model_start_common(self)` (line 99)

#### `on_text_common(self)` (line 103)

#### `on_retriever_start_common(self)` (line 106)

#### `on_retriever_end_common(self)` (line 110)

#### `on_retriever_error_common(self)` (line 114)

#### `ignore_llm(self)` (line 123)

Whether to ignore LLM callbacks.

#### `ignore_chain(self)` (line 128)

Whether to ignore chain callbacks.

#### `ignore_agent(self)` (line 133)

Whether to ignore agent callbacks.

#### `ignore_retriever(self)` (line 138)

Whether to ignore retriever callbacks.

#### `on_llm_start(self)` (line 143)

#### `on_llm_new_token(self)` (line 151)

#### `on_llm_end(self)` (line 159)

#### `on_llm_error(self)` (line 167)

#### `on_retry(self)` (line 175)

#### `on_chain_start(self)` (line 183)

#### `on_chain_end(self)` (line 191)

#### `on_chain_error(self)` (line 199)

#### `on_tool_start(self)` (line 207)

#### `on_tool_end(self)` (line 215)

#### `on_tool_error(self)` (line 223)

#### `on_agent_action(self)` (line 231)

#### `on_agent_finish(self)` (line 239)

#### `on_text(self)` (line 247)

#### `on_retriever_start(self)` (line 255)

#### `on_retriever_end(self)` (line 263)

#### `on_retriever_error(self)` (line 271)

#### `__deepcopy__(self, memo)` (line 279)

#### `on_chat_model_start(self, serialized, messages)` (line 285)

#### `ignore_llm(self)` (line 302)

Whether to ignore LLM callbacks.

#### `ignore_chain(self)` (line 307)

Whether to ignore chain callbacks.

#### `ignore_agent(self)` (line 312)

Whether to ignore agent callbacks.

#### `__deepcopy__(self, memo)` (line 429)

### Dependencies

**Imported modules:**
- `itertools.chain`
- `langchain_core.callbacks.base.AsyncCallbackHandler`
- `langchain_core.callbacks.base.BaseCallbackHandler`
- `langchain_core.messages.BaseMessage`
- `pydantic.BaseModel`
- `typing.Any`
- `typing_extensions.override`
- `uuid.UUID`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/tests/unit_tests/fake/callbacks_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
