# File Documentation: libs/langchain/tests/unit_tests/indexes/test_api.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/indexes/test_api.py`
- **Filename**: `test_api.py`
- **Extension**: `.py`
- **Size**: 344 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/indexes/test_api.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/indexes/test_api.py`

This file contains 15 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.indexes import __all__`

#### Functions

This file defines the following functions:

- `test_all()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/indexes/test_api.py](../../../../../libs/langchain/tests/unit_tests/indexes/test_api.py)
- **Keyword Index**: [test_api.py_kw.md](./test_api.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

