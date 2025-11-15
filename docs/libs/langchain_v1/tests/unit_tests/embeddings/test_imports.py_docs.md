# File Documentation: libs/langchain_v1/tests/unit_tests/embeddings/test_imports.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/embeddings/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 184 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/embeddings/test_imports.py`.

## Original Source

```py
from langchain import embeddings

EXPECTED_ALL = [
    "Embeddings",
    "init_embeddings",
]


def test_all_imports() -> None:
    assert set(embeddings.__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/embeddings/test_imports.py`

This file contains 11 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain import embeddings`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/embeddings/test_imports.py](../../../../../libs/langchain_v1/tests/unit_tests/embeddings/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

