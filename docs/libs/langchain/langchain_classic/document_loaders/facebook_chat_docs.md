# Documentation: facebook_chat.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/facebook_chat.py`
- **Type**: .py
- **Size**: 854 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_loaders import FacebookChatLoader
    from langchain_community.document_loaders.facebook_chat import concatenate_rows

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "concatenate_rows": "langchain_community.document_loaders.facebook_chat",
    "FacebookChatLoader": "langchain_community.document_loaders",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "FacebookChatLoader",
    "concatenate_rows",
]

```

## Overview

This is a Python source file: `facebook_chat.py`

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

Look for tests in `tests/` directories matching `test_facebook_chat.py` or `libs_langchain_langchain_classic_document_loaders_facebook_chat_test.py`
