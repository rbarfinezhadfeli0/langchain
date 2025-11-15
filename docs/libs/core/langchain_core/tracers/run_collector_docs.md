# Documentation: run_collector.py

## File Metadata

- **Path**: `libs/core/langchain_core/tracers/run_collector.py`
- **Type**: .py
- **Size**: 1265 bytes
- **Lines**: 41

## Original Source

```py
"""A tracer that collects all nested runs in a list."""

from typing import Any
from uuid import UUID

from langchain_core.tracers.base import BaseTracer
from langchain_core.tracers.schemas import Run


class RunCollectorCallbackHandler(BaseTracer):
    """Tracer that collects all nested runs in a list.

    This tracer is useful for inspection and evaluation purposes.
    """

    name: str = "run-collector_callback_handler"

    def __init__(self, example_id: UUID | str | None = None, **kwargs: Any) -> None:
        """Initialize the RunCollectorCallbackHandler.

        Args:
            example_id: The ID of the example being traced. (default: None).
                It can be either a UUID or a string.
            **kwargs: Additional keyword arguments.
        """
        super().__init__(**kwargs)
        self.example_id = (
            UUID(example_id) if isinstance(example_id, str) else example_id
        )
        self.traced_runs: list[Run] = []

    def _persist_run(self, run: Run) -> None:
        """Persist a run by adding it to the traced_runs list.

        Args:
            run: The run to be persisted.
        """
        run_ = run.copy()
        run_.reference_example_id = self.example_id
        self.traced_runs.append(run_)

```

## Overview

This is a Python source file: `run_collector.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

A tracer that collects all nested runs in a list.

## Detailed Analysis

### Classes

#### `RunCollectorCallbackHandler`
- Inherits from: `BaseTracer`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_run_collector.py` or `libs_core_langchain_core_tracers_run_collector_test.py`
