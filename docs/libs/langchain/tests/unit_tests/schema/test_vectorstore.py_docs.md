# File Documentation: libs/langchain/tests/unit_tests/schema/test_vectorstore.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_vectorstore.py`
- **Filename**: `test_vectorstore.py`
- **Extension**: `.py`
- **Size**: 199 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/test_vectorstore.py`.

## Original Source

```py
from langchain_classic.schema.vectorstore import __all__

EXPECTED_ALL = ["VectorStore", "VectorStoreRetriever", "VST"]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/test_vectorstore.py`

This file contains 8 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.vectorstore import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/test_vectorstore.py](../../../../../libs/langchain/tests/unit_tests/schema/test_vectorstore.py)
- **Keyword Index**: [test_vectorstore.py_kw.md](./test_vectorstore.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

