# Documentation: sql.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/memory/chat_message_histories/sql.py`
- **Type**: .py
- **Size**: 1041 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chat_message_histories import SQLChatMessageHistory
    from langchain_community.chat_message_histories.sql import (
        BaseMessageConverter,
        DefaultMessageConverter,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "BaseMessageConverter": "langchain_community.chat_message_histories.sql",
    "DefaultMessageConverter": "langchain_community.chat_message_histories.sql",
    "SQLChatMessageHistory": "langchain_community.chat_message_histories",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BaseMessageConverter",
    "DefaultMessageConverter",
    "SQLChatMessageHistory",
]

```

## Overview

This is a Python source file: `sql.py`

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

Look for tests in `tests/` directories matching `test_sql.py` or `libs_langchain_langchain_classic_memory_chat_message_histories_sql_test.py`
