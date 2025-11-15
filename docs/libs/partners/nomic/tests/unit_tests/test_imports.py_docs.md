# File Documentation: libs/partners/nomic/tests/unit_tests/test_imports.py

## File Metadata

- **Path**: `libs/partners/nomic/tests/unit_tests/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 291 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/nomic/tests/unit_tests/test_imports.py`.

## Original Source

```py
"""Unit tests for imports in Nomic partner integration."""

from langchain_nomic import __all__

EXPECTED_ALL = [
    "NomicEmbeddings",
]


def test_all_imports() -> None:
    """Test that all expected imports are present in `__all__`."""
    assert sorted(EXPECTED_ALL) == sorted(__all__)

```

## High-Level Overview

**File**: `libs/partners/nomic/tests/unit_tests/test_imports.py`

This file contains 13 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_nomic import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/nomic/tests/unit_tests/test_imports.py](../../../../../libs/partners/nomic/tests/unit_tests/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

