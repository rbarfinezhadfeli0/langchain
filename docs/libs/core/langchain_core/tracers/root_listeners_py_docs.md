# Documentation: libs/core/langchain_core/tracers/root_listeners.py

## File Metadata
- **Path**: `libs/core/langchain_core/tracers/root_listeners.py`
- **Type**: .py
- **Size**: 4097 bytes (4.00 KB)
- **Lines**: 131
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Tracers that call listeners."""

from collections.abc import Awaitable, Callable
from typing import TYPE_CHECKING

from langchain_core.runnables.config import (
    RunnableConfig,
    acall_func_with_variable_args,
    call_func_with_variable_args,
)
from langchain_core.tracers.base import AsyncBaseTracer, BaseTracer
from langchain_core.tracers.schemas import Run

if TYPE_CHECKING:
    from uuid import UUID

Listener = Callable[[Run], None] | Callable[[Run, RunnableConfig], None]
AsyncListener = (
    Callable[[Run], Awaitable[None]] | Callable[[Run, RunnableConfig], Awaitable[None]]
)


class RootListenersTracer(BaseTracer):
    """Tracer that calls listeners on run start, end, and error."""

    log_missing_parent = False
    """Whether to log a warning if the parent is missing."""

    def __init__(
        self,
        *,
        config: RunnableConfig,
        on_start: Listener | None,
        on_end: Listener | None,
        on_error: Listener | None,
    ) -> None:
        """Initialize the tracer.

        Args:
            config: The runnable config.
            on_start: The listener to call on run start.
            on_end: The listener to call on run end.
            on_error: The listener to call on run error
        """
        super().__init__(_schema_format="original+chat")

        self.config = config
        self._arg_on_start = on_start
        self._arg_on_end = on_end
        self._arg_on_error = on_error
        self.root_id: UUID | None = None

    def _persist_run(self, run: Run) -> None:
        # This is a legacy method only called once for an entire run tree
        # therefore not useful here
        pass

    def _on_run_create(self, run: Run) -> None:
        if self.root_id is not None:
            return

        self.root_id = run.id

        if self._arg_on_start is not None:
            call_func_with_variable_args(self._arg_on_start, run, self.config)

    def _on_run_update(self, run: Run) -> None:
        if run.id != self.root_id:
            return

        if run.error is None:
            if self._arg_on_end is not None:
                call_func_with_variable_args(self._arg_on_end, run, self.config)
        elif self._arg_on_error is not None:
            call_func_with_variable_args(self._arg_on_error, run, self.config)


class AsyncRootListenersTracer(AsyncBaseTracer):
    """Async Tracer that calls listeners on run start, end, and error."""

    log_missing_parent = False
    """Whether to log a warning if the parent is missing."""

    def __init__(
        self,
        *,
        config: RunnableConfig,
        on_start: AsyncListener | None,
        on_end: AsyncListener | None,
        on_error: AsyncListener | None,
    ) -> None:
        """Initialize the tracer.

        Args:
            config: The runnable config.
            on_start: The listener to call on run start.
            on_end: The listener to call on run end.
            on_error: The listener to call on run error
        """
        super().__init__(_schema_format="original+chat")

        self.config = config
        self._arg_on_start = on_start
        self._arg_on_end = on_end
        self._arg_on_error = on_error
        self.root_id: UUID | None = None

    async def _persist_run(self, run: Run) -> None:
        # This is a legacy method only called once for an entire run tree
        # therefore not useful here
        pass

    async def _on_run_create(self, run: Run) -> None:
        if self.root_id is not None:
            return

        self.root_id = run.id

        if self._arg_on_start is not None:
            await acall_func_with_variable_args(self._arg_on_start, run, self.config)

    async def _on_run_update(self, run: Run) -> None:
        if run.id != self.root_id:
            return

        if run.error is None:
            if self._arg_on_end is not None:
                await acall_func_with_variable_args(self._arg_on_end, run, self.config)
        elif self._arg_on_error is not None:
            await acall_func_with_variable_args(self._arg_on_error, run, self.config)

```

---

## High-Level Overview

**Module Description:**
Tracers that call listeners.

**Summary:**
- **Imports**: 10 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Classes

#### `RootListenersTracer` (line 23)

Tracer that calls listeners on run start, end, and error.

**Methods**: `__init__`, `_persist_run`, `_on_run_create`, `_on_run_update`

#### `AsyncRootListenersTracer` (line 78)

Async Tracer that calls listeners on run start, end, and error.

**Methods**: `__init__`

### Functions

#### `__init__(self)` (line 29)

Initialize the tracer.

Args:
    config: The runnable config.
    on_start: The listener to call on run start.
    on_end: The listener to call on run end.
    on_error: The listener to call on run error

#### `_persist_run(self, run)` (line 53)

#### `_on_run_create(self, run)` (line 58)

#### `_on_run_update(self, run)` (line 67)

#### `__init__(self)` (line 84)

Initialize the tracer.

Args:
    config: The runnable config.
    on_start: The listener to call on run start.
    on_end: The listener to call on run end.
    on_error: The listener to call on run error

### Dependencies

**Imported modules:**
- `collections.abc.Awaitable`
- `collections.abc.Callable`
- `langchain_core.runnables.config.RunnableConfig`
- `langchain_core.runnables.config.acall_func_with_variable_args`
- `langchain_core.runnables.config.call_func_with_variable_args`
- `langchain_core.tracers.base.AsyncBaseTracer`
- `langchain_core.tracers.base.BaseTracer`
- `langchain_core.tracers.schemas.Run`
- `typing.TYPE_CHECKING`
- `uuid.UUID`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/tracers/root_listeners_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
