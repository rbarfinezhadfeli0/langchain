# Documentation: libs/partners/anthropic/tests/unit_tests/_utils.py

## File Metadata
- **Path**: `libs/partners/anthropic/tests/unit_tests/_utils.py`
- **Type**: .py
- **Size**: 5910 bytes (5.77 KB)
- **Lines**: 259
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""A fake callback handler for testing purposes."""

from __future__ import annotations

from typing import Any

from langchain_core.callbacks import BaseCallbackHandler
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
        self,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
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
    def __deepcopy__(self, memo: dict) -> FakeCallbackHandler:  # type: ignore[override]
        return self

```

---

## High-Level Overview

**Module Description:**
A fake callback handler for testing purposes.

**Summary:**
- **Imports**: 4 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 40 function definitions

---

## Detailed Walkthrough

### Classes

#### `BaseFakeCallbackHandler` (line 11)

Base fake callback handler for testing.

#### `BaseFakeCallbackHandlerMixin` (line 44)

Base fake callback handler mixin for testing.

**Methods**: `on_llm_start_common`, `on_llm_end_common`, `on_llm_error_common`, `on_llm_new_token_common`, `on_retry_common`, `on_chain_start_common`, `on_chain_end_common`, `on_chain_error_common`, `on_tool_start_common`, `on_tool_end_common`, `on_tool_error_common`, `on_agent_action_common`, `on_agent_finish_common`, `on_chat_model_start_common`, `on_text_common`, `on_retriever_start_common`, `on_retriever_end_common`, `on_retriever_error_common`

#### `FakeCallbackHandler` (line 114)

Fake callback handler for testing.

**Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `on_llm_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_retry`, `on_chain_start`, `on_chain_end`, `on_chain_error`, `on_tool_start`, `on_tool_end`, `on_tool_error`, `on_agent_action`, `on_agent_finish`, `on_text`, `on_retriever_start`, `on_retriever_end`, `on_retriever_error`, `__deepcopy__`

### Functions

#### `on_llm_start_common(self)` (line 47)

#### `on_llm_end_common(self)` (line 51)

#### `on_llm_error_common(self)` (line 55)

#### `on_llm_new_token_common(self)` (line 58)

#### `on_retry_common(self)` (line 61)

#### `on_chain_start_common(self)` (line 64)

#### `on_chain_end_common(self)` (line 68)

#### `on_chain_error_common(self)` (line 72)

#### `on_tool_start_common(self)` (line 75)

#### `on_tool_end_common(self)` (line 79)

#### `on_tool_error_common(self)` (line 83)

#### `on_agent_action_common(self)` (line 86)

#### `on_agent_finish_common(self)` (line 90)

#### `on_chat_model_start_common(self)` (line 94)

#### `on_text_common(self)` (line 98)

#### `on_retriever_start_common(self)` (line 101)

#### `on_retriever_end_common(self)` (line 105)

#### `on_retriever_error_common(self)` (line 109)

#### `ignore_llm(self)` (line 118)

Whether to ignore LLM callbacks.

#### `ignore_chain(self)` (line 123)

Whether to ignore chain callbacks.

#### `ignore_agent(self)` (line 128)

Whether to ignore agent callbacks.

#### `ignore_retriever(self)` (line 133)

Whether to ignore retriever callbacks.

#### `on_llm_start(self)` (line 137)

#### `on_llm_new_token(self)` (line 144)

#### `on_llm_end(self)` (line 151)

#### `on_llm_error(self)` (line 158)

#### `on_retry(self)` (line 165)

#### `on_chain_start(self)` (line 172)

#### `on_chain_end(self)` (line 179)

#### `on_chain_error(self)` (line 186)

#### `on_tool_start(self)` (line 193)

#### `on_tool_end(self)` (line 200)

#### `on_tool_error(self)` (line 207)

#### `on_agent_action(self)` (line 214)

#### `on_agent_finish(self)` (line 221)

#### `on_text(self)` (line 228)

#### `on_retriever_start(self)` (line 235)

#### `on_retriever_end(self)` (line 242)

#### `on_retriever_error(self)` (line 249)

#### `__deepcopy__(self, memo)` (line 257)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_core.callbacks.BaseCallbackHandler`
- `pydantic.BaseModel`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/anthropic/tests/unit_tests/_utils_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
