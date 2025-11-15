# Documentation: _streaming.py

## File Metadata

- **Path**: `libs/core/langchain_core/tracers/_streaming.py`
- **Type**: .py
- **Size**: 982 bytes
- **Lines**: 34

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

## Overview

This is a Python source file: `_streaming.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Internal tracers used for stream_log and astream events implementations.

## Detailed Analysis

### Classes

#### `_StreamingCallbackHandler`
- Inherits from: `typing.Protocol[T]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test__streaming.py` or `libs_core_langchain_core_tracers__streaming_test.py`
