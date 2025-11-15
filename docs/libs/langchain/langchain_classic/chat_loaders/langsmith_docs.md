# Documentation: langsmith.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chat_loaders/langsmith.py`
- **Type**: .py
- **Size**: 859 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chat_loaders.langsmith import (
        LangSmithDatasetChatLoader,
        LangSmithRunChatLoader,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "LangSmithRunChatLoader": "langchain_community.chat_loaders.langsmith",
    "LangSmithDatasetChatLoader": "langchain_community.chat_loaders.langsmith",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "LangSmithDatasetChatLoader",
    "LangSmithRunChatLoader",
]

```

## Overview

This is a Python source file: `langsmith.py`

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

Look for tests in `tests/` directories matching `test_langsmith.py` or `libs_langchain_langchain_classic_chat_loaders_langsmith_test.py`
