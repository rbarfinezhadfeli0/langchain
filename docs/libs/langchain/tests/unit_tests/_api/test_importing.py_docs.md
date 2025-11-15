# File Documentation: libs/langchain/tests/unit_tests/_api/test_importing.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/_api/test_importing.py`
- **Filename**: `test_importing.py`
- **Extension**: `.py`
- **Size**: 1,128 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/_api/test_importing.py`.

## Original Source

```py
from langchain_classic._api.module_import import create_importer


def test_import_from_non_deprecated_path() -> None:
    """Test importing all modules in langchain."""
    module_lookup = {
        "Document": "langchain_core.documents",
    }
    lookup = create_importer(__package__, module_lookup=module_lookup)
    imported_doc = lookup("Document")
    from langchain_core.documents import Document

    assert imported_doc is Document


def test_import_from_deprecated_path() -> None:
    """Test importing all modules in langchain."""
    module_lookup = {
        "Document": "langchain_core.documents",
    }
    lookup = create_importer(__package__, deprecated_lookups=module_lookup)
    imported_doc = lookup("Document")

    from langchain_core.documents import Document

    assert imported_doc is Document


def test_import_using_fallback_module() -> None:
    """Test import using fallback module."""
    lookup = create_importer(__package__, fallback_module="langchain_core.documents")
    imported_doc = lookup("Document")
    from langchain_core.documents import Document

    assert imported_doc is Document

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/_api/test_importing.py`

This file contains 36 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic._api.module_import import create_importer`

#### Functions

This file defines the following functions:

- `test_import_from_non_deprecated_path()`
- `test_import_from_deprecated_path()`
- `test_import_using_fallback_module()`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/_api/test_importing.py](../../../../../libs/langchain/tests/unit_tests/_api/test_importing.py)
- **Keyword Index**: [test_importing.py_kw.md](./test_importing.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

