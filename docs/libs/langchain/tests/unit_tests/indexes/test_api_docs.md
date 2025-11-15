# Documentation: test_api.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/indexes/test_api.py`
- **Type**: .py
- **Size**: 344 bytes
- **Lines**: 15

## Original Source

```py
from langchain_classic.indexes import __all__


def test_all() -> None:
    """Use to catch obvious breaking changes."""
    expected = [
        "aindex",
        "GraphIndexCreator",
        "index",
        "IndexingResult",
        "SQLRecordManager",
        "VectorstoreIndexCreator",
    ]
    assert sorted(__all__) == sorted(expected)

```

## Overview

This is a Python source file: `test_api.py`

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
