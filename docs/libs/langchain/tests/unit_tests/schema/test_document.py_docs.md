# File Documentation: libs/langchain/tests/unit_tests/schema/test_document.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_document.py`
- **Filename**: `test_document.py`
- **Extension**: `.py`
- **Size**: 189 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/test_document.py`.

## Original Source

```py
from langchain_classic.schema.document import __all__

EXPECTED_ALL = ["BaseDocumentTransformer", "Document"]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/test_document.py`

This file contains 8 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.document import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/test_document.py](../../../../../libs/langchain/tests/unit_tests/schema/test_document.py)
- **Keyword Index**: [test_document.py_kw.md](./test_document.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

