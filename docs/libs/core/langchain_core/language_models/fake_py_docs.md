# Documentation: libs/core/langchain_core/language_models/fake.py

## File Metadata
- **Path**: `libs/core/langchain_core/language_models/fake.py`
- **Type**: .py
- **Size**: 3732 bytes (3.64 KB)
- **Lines**: 138
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Fake LLMs for testing purposes."""

import asyncio
import time
from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from typing_extensions import override

from langchain_core.callbacks import (
    AsyncCallbackManagerForLLMRun,
    CallbackManagerForLLMRun,
)
from langchain_core.language_models import LanguageModelInput
from langchain_core.language_models.llms import LLM
from langchain_core.runnables import RunnableConfig


class FakeListLLM(LLM):
    """Fake LLM for testing purposes."""

    responses: list[str]
    """List of responses to return in order."""
    # This parameter should be removed from FakeListLLM since
    # it's only used by sub-classes.
    sleep: float | None = None
    """Sleep time in seconds between responses.

    Ignored by FakeListLLM, but used by sub-classes.
    """
    i: int = 0
    """Internally incremented after every model invocation.

    Useful primarily for testing purposes.
    """

    @property
    @override
    def _llm_type(self) -> str:
        """Return type of llm."""
        return "fake-list"

    @override
    def _call(
        self,
        prompt: str,
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> str:
        """Return next response."""
        response = self.responses[self.i]
        if self.i < len(self.responses) - 1:
            self.i += 1
        else:
            self.i = 0
        return response

    @override
    async def _acall(
        self,
        prompt: str,
        stop: list[str] | None = None,
        run_manager: AsyncCallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> str:
        """Return next response."""
        response = self.responses[self.i]
        if self.i < len(self.responses) - 1:
            self.i += 1
        else:
            self.i = 0
        return response

    @property
    @override
    def _identifying_params(self) -> Mapping[str, Any]:
        return {"responses": self.responses}


class FakeListLLMError(Exception):
    """Fake error for testing purposes."""


class FakeStreamingListLLM(FakeListLLM):
    """Fake streaming list LLM for testing purposes.

    An LLM that will return responses from a list in order.

    This model also supports optionally sleeping between successive
    chunks in a streaming implementation.
    """

    error_on_chunk_number: int | None = None
    """If set, will raise an exception on the specified chunk number."""

    @override
    def stream(
        self,
        input: LanguageModelInput,
        config: RunnableConfig | None = None,
        *,
        stop: list[str] | None = None,
        **kwargs: Any,
    ) -> Iterator[str]:
        result = self.invoke(input, config)
        for i_c, c in enumerate(result):
            if self.sleep is not None:
                time.sleep(self.sleep)

            if (
                self.error_on_chunk_number is not None
                and i_c == self.error_on_chunk_number
            ):
                raise FakeListLLMError
            yield c

    @override
    async def astream(
        self,
        input: LanguageModelInput,
        config: RunnableConfig | None = None,
        *,
        stop: list[str] | None = None,
        **kwargs: Any,
    ) -> AsyncIterator[str]:
        result = await self.ainvoke(input, config)
        for i_c, c in enumerate(result):
            if self.sleep is not None:
                await asyncio.sleep(self.sleep)

            if (
                self.error_on_chunk_number is not None
                and i_c == self.error_on_chunk_number
            ):
                raise FakeListLLMError
            yield c

```

---

## High-Level Overview

**Module Description:**
Fake LLMs for testing purposes.

**Summary:**
- **Imports**: 12 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 4 function definitions

---

## Detailed Walkthrough

### Classes

#### `FakeListLLM` (line 19)

Fake LLM for testing purposes.

**Methods**: `_llm_type`, `_call`, `_identifying_params`

#### `FakeListLLMError` (line 81)

Fake error for testing purposes.

#### `FakeStreamingListLLM` (line 85)

Fake streaming list LLM for testing purposes.

An LLM that will return responses from a list in order.

This model also supports optionally sleeping between successive
chunks in a streaming implementation.

**Methods**: `stream`

### Functions

#### `_llm_type(self)` (line 39)

Return type of llm.

#### `_call(self, prompt, stop, run_manager)` (line 44)

Return next response.

#### `_identifying_params(self)` (line 77)

#### `stream(self, input, config)` (line 98)

### Dependencies

**Imported modules:**
- `asyncio`
- `collections.abc.AsyncIterator`
- `collections.abc.Iterator`
- `collections.abc.Mapping`
- `langchain_core.callbacks.AsyncCallbackManagerForLLMRun`
- `langchain_core.callbacks.CallbackManagerForLLMRun`
- `langchain_core.language_models.LanguageModelInput`
- `langchain_core.language_models.llms.LLM`
- `langchain_core.runnables.RunnableConfig`
- `time`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/language_models/fake_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
