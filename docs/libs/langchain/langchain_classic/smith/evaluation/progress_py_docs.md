# Documentation: libs/langchain/langchain_classic/smith/evaluation/progress.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/smith/evaluation/progress.py`
- **Type**: .py
- **Size**: 3710 bytes (3.62 KB)
- **Lines**: 147
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""A simple progress bar for the console."""

import threading
from collections.abc import Sequence
from typing import Any
from uuid import UUID

from langchain_core.callbacks import base as base_callbacks
from langchain_core.documents import Document
from langchain_core.outputs import LLMResult
from typing_extensions import override


class ProgressBarCallback(base_callbacks.BaseCallbackHandler):
    """A simple progress bar for the console."""

    def __init__(
        self,
        total: int,
        ncols: int = 50,
        end_with: str = "\n",
    ):
        """Initialize the progress bar.

        Args:
            total: The total number of items to be processed.
            ncols: The character width of the progress bar.
            end_with: Last string to print after progress bar reaches end.
            **kwargs: Additional keyword arguments.
        """
        self.total = total
        self.ncols = ncols
        self.end_with = end_with
        self.counter = 0
        self.lock = threading.Lock()
        self._print_bar()

    def increment(self) -> None:
        """Increment the counter and update the progress bar."""
        with self.lock:
            self.counter += 1
            self._print_bar()

    def _print_bar(self) -> None:
        """Print the progress bar to the console."""
        progress = self.counter / self.total
        arrow = "-" * int(round(progress * self.ncols) - 1) + ">"
        spaces = " " * (self.ncols - len(arrow))
        end = "" if self.counter < self.total else self.end_with
        print(f"\r[{arrow + spaces}] {self.counter}/{self.total}", end=end)  # noqa: T201

    @override
    def on_chain_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

    @override
    def on_chain_end(
        self,
        outputs: dict[str, Any],
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

    @override
    def on_retriever_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

    @override
    def on_retriever_end(
        self,
        documents: Sequence[Document],
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

    @override
    def on_llm_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

    @override
    def on_llm_end(
        self,
        response: LLMResult,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

    @override
    def on_tool_error(
        self,
        error: BaseException,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

    @override
    def on_tool_end(
        self,
        output: str,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        **kwargs: Any,
    ) -> Any:
        if parent_run_id is None:
            self.increment()

```

---

## High-Level Overview

**Module Description:**
A simple progress bar for the console.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 11 function definitions

---

## Detailed Walkthrough

### Classes

#### `ProgressBarCallback` (line 14)

A simple progress bar for the console.

**Methods**: `__init__`, `increment`, `_print_bar`, `on_chain_error`, `on_chain_end`, `on_retriever_error`, `on_retriever_end`, `on_llm_error`, `on_llm_end`, `on_tool_error`, `on_tool_end`

### Functions

#### `__init__(self, total, ncols, end_with)` (line 17)

Initialize the progress bar.

Args:
    total: The total number of items to be processed.
    ncols: The character width of the progress bar.
    end_with: Last string to print after progress bar reaches end.
    **kwargs: Additional keyword arguments.

#### `increment(self)` (line 38)

Increment the counter and update the progress bar.

#### `_print_bar(self)` (line 44)

Print the progress bar to the console.

#### `on_chain_error(self, error)` (line 53)

#### `on_chain_end(self, outputs)` (line 65)

#### `on_retriever_error(self, error)` (line 77)

#### `on_retriever_end(self, documents)` (line 89)

#### `on_llm_error(self, error)` (line 101)

#### `on_llm_end(self, response)` (line 113)

#### `on_tool_error(self, error)` (line 125)

#### `on_tool_end(self, output)` (line 137)

### Dependencies

**Imported modules:**
- `collections.abc.Sequence`
- `langchain_core.callbacks.base`
- `langchain_core.documents.Document`
- `langchain_core.outputs.LLMResult`
- `threading`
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

Look for tests in: `libs/langchain/langchain_classic/smith/evaluation/progress_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
