# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/blob_loaders/__init__.py`
- **Type**: .py
- **Size**: 1013 bytes
- **Lines**: 37

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_core.document_loaders import Blob, BlobLoader

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_loaders import (
        FileSystemBlobLoader,
        YoutubeAudioLoader,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "BlobLoader": "langchain_community.document_loaders",
    "Blob": "langchain_community.document_loaders",
    "FileSystemBlobLoader": "langchain_community.document_loaders",
    "YoutubeAudioLoader": "langchain_community.document_loaders",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Blob",
    "BlobLoader",
    "FileSystemBlobLoader",
    "YoutubeAudioLoader",
]

```

## Overview

This is a Python source file: `__init__.py`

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

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_document_loaders_blob_loaders___init___test.py`
