# File Documentation: libs/core/langchain_core/tracers/run_collector.py

## File Metadata

- **Path**: `libs/core/langchain_core/tracers/run_collector.py`
- **Filename**: `run_collector.py`
- **Extension**: `.py`
- **Size**: 1,265 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/tracers/run_collector.py`.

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

## High-Level Overview

**File**: `libs/core/langchain_core/tracers/run_collector.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `uuid import UUID`
- `langchain_core.tracers.base import BaseTracer`
- `langchain_core.tracers.schemas import Run`

#### Classes

This file defines the following classes:

- `RunCollectorCallbackHandler`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/tracers/run_collector.py](../../../../libs/core/langchain_core/tracers/run_collector.py)
- **Keyword Index**: [run_collector.py_kw.md](./run_collector.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

