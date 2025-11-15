# File Documentation: libs/core/tests/unit_tests/documents/test_document.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/documents/test_document.py`
- **Filename**: `test_document.py`
- **Extension**: `.py`
- **Size**: 370 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/documents/test_document.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/documents/test_document.py`

This file contains 13 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`

#### Functions

This file defines the following functions:

- `test_init()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/documents/test_document.py](../../../../../libs/core/tests/unit_tests/documents/test_document.py)
- **Keyword Index**: [test_document.py_kw.md](./test_document.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

