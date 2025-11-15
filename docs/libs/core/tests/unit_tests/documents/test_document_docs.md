# Documentation: test_document.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/documents/test_document.py`
- **Type**: .py
- **Size**: 370 bytes
- **Lines**: 13

## Original Source

```py
from langchain_core.documents import Document


def test_init() -> None:
    for doc in [
        Document(page_content="foo"),
        Document(page_content="foo", metadata={"a": 1}),
        Document(page_content="foo", id=None),
        Document(page_content="foo", id="1"),
        Document(page_content="foo", id=1),
    ]:
        assert isinstance(doc, Document)

```

## Overview

This is a Python source file: `test_document.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_init()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
