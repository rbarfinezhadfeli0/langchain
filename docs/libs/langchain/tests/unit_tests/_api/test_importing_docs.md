# Documentation: test_importing.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/_api/test_importing.py`
- **Type**: .py
- **Size**: 1128 bytes
- **Lines**: 36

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

## Overview

This is a Python source file: `test_importing.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test importing all modules in langchain.

## Detailed Analysis

### Functions

#### `test_import_from_non_deprecated_path()`
- Returns: `None`

#### `test_import_from_deprecated_path()`
- Returns: `None`

#### `test_import_using_fallback_module()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
