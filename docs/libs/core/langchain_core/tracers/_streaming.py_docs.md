# File Documentation: libs/core/langchain_core/tracers/_streaming.py

## File Metadata

- **Path**: `libs/core/langchain_core/tracers/_streaming.py`
- **Filename**: `_streaming.py`
- **Extension**: `.py`
- **Size**: 982 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/tracers/_streaming.py`.

## Original Source

```py
"""Internal tracers used for stream_log and astream events implementations."""

import typing
from collections.abc import AsyncIterator, Iterator
from uuid import UUID

T = typing.TypeVar("T")


# THIS IS USED IN LANGGRAPH.
@typing.runtime_checkable
class _StreamingCallbackHandler(typing.Protocol[T]):
    """Types for streaming callback handlers.

    This is a common mixin that the callback handlers
    for both astream events and astream log inherit from.

    The `tap_output_aiter` method is invoked in some contexts
    to produce callbacks for intermediate results.
    """

    def tap_output_aiter(
        self, run_id: UUID, output: AsyncIterator[T]
    ) -> AsyncIterator[T]:
        """Used for internal astream_log and astream events implementations."""

    def tap_output_iter(self, run_id: UUID, output: Iterator[T]) -> Iterator[T]:
        """Used for internal astream_log and astream events implementations."""


__all__ = [
    "_StreamingCallbackHandler",
]

```

## High-Level Overview

**File**: `libs/core/langchain_core/tracers/_streaming.py`

This file contains 34 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing`
- `collections.abc import AsyncIterator, Iterator`
- `uuid import UUID`

#### Classes

This file defines the following classes:

- `_StreamingCallbackHandler`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/tracers/_streaming.py](../../../../libs/core/langchain_core/tracers/_streaming.py)
- **Keyword Index**: [_streaming.py_kw.md](./_streaming.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

