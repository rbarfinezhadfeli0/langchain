# Documentation: test_str.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/documents/test_str.py`
- **Type**: .py
- **Size**: 637 bytes
- **Lines**: 21

## Original Source

```py
from langchain_core.documents import Document


def test_str() -> None:
    assert str(Document(page_content="Hello, World!")) == "page_content='Hello, World!'"
    assert (
        str(Document(page_content="Hello, World!", metadata={"a": 3}))
        == "page_content='Hello, World!' metadata={'a': 3}"
    )


def test_repr() -> None:
    assert (
        repr(Document(page_content="Hello, World!"))
        == "Document(metadata={}, page_content='Hello, World!')"
    )
    assert (
        repr(Document(page_content="Hello, World!", metadata={"a": 3}))
        == "Document(metadata={'a': 3}, page_content='Hello, World!')"
    )

```

## Overview

This is a Python source file: `test_str.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_str()`
- Returns: `None`

#### `test_repr()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
