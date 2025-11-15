# Documentation: test_public_api.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/indexing/test_public_api.py`
- **Type**: .py
- **Size**: 403 bytes
- **Lines**: 17

## Original Source

```py
from langchain_core.indexing import __all__


def test_all() -> None:
    """Use to catch obvious breaking changes."""
    assert list(__all__) == sorted(__all__, key=str)
    assert set(__all__) == {
        "aindex",
        "DeleteResponse",
        "DocumentIndex",
        "index",
        "IndexingResult",
        "InMemoryRecordManager",
        "RecordManager",
        "UpsertResponse",
    }

```

## Overview

This is a Python source file: `test_public_api.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Use to catch obvious breaking changes.

## Detailed Analysis

### Functions

#### `test_all()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
