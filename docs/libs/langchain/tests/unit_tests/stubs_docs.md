# Documentation: stubs.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/stubs.py`
- **Type**: .py
- **Size**: 639 bytes
- **Lines**: 24

## Original Source

```py
from langchain_core.messages import AIMessage, AIMessageChunk
from pydantic import BaseModel


class _AnyIDMixin(BaseModel):
    def __eq__(self, other: object) -> bool:
        if isinstance(other, BaseModel):
            dump = self.model_dump()
            dump.pop("id")
            other_dump = other.model_dump()
            other_dump.pop("id")
            return dump == other_dump
        return False

    __hash__ = None  # type: ignore[assignment]


class _AnyIdAIMessage(AIMessage, _AnyIDMixin):
    """AIMessage with any ID."""


class _AnyIdAIMessageChunk(AIMessageChunk, _AnyIDMixin):
    """AIMessageChunk with any ID."""

```

## Overview

This is a Python source file: `stubs.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

AIMessage with any ID.

## Detailed Analysis

### Classes

#### `_AnyIDMixin`
- Inherits from: `BaseModel`

#### `_AnyIdAIMessage`
- Inherits from: `AIMessage, _AnyIDMixin`

#### `_AnyIdAIMessageChunk`
- Inherits from: `AIMessageChunk, _AnyIDMixin`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_stubs.py` or `libs_langchain_tests_unit_tests_stubs_test.py`
