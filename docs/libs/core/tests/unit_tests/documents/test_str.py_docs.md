# File Documentation: libs/core/tests/unit_tests/documents/test_str.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/documents/test_str.py`
- **Filename**: `test_str.py`
- **Extension**: `.py`
- **Size**: 637 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/documents/test_str.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/documents/test_str.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`

#### Functions

This file defines the following functions:

- `test_str()`
- `test_repr()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/documents/test_str.py](../../../../../libs/core/tests/unit_tests/documents/test_str.py)
- **Keyword Index**: [test_str.py_kw.md](./test_str.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

