# Documentation: schema.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/blob_loaders/schema.py`
- **Type**: .py
- **Size**: 672 bytes
- **Lines**: 27

## Original Source

```py
from typing import Any

from langchain_core.document_loaders import Blob, BlobLoader

from langchain_classic._api import create_importer

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "Blob": "langchain_community.document_loaders",
    "BlobLoader": "langchain_community.document_loaders",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Blob",
    "BlobLoader",
]

```

## Overview

This is a Python source file: `schema.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Look up attributes dynamically.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_schema.py` or `libs_langchain_langchain_classic_document_loaders_blob_loaders_schema_test.py`
