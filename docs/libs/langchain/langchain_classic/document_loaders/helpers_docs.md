# Documentation: helpers.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/helpers.py`
- **Type**: .py
- **Size**: 820 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_loaders.helpers import (
        FileEncoding,
        detect_file_encodings,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "FileEncoding": "langchain_community.document_loaders.helpers",
    "detect_file_encodings": "langchain_community.document_loaders.helpers",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "FileEncoding",
    "detect_file_encodings",
]

```

## Overview

This is a Python source file: `helpers.py`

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

Look for tests in `tests/` directories matching `test_helpers.py` or `libs_langchain_langchain_classic_document_loaders_helpers_test.py`
