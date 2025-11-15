# Documentation: bedrock.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chat_models/bedrock.py`
- **Type**: .py
- **Size**: 765 bytes
- **Lines**: 28

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chat_models.bedrock import BedrockChat, ChatPromptAdapter

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "ChatPromptAdapter": "langchain_community.chat_models.bedrock",
    "BedrockChat": "langchain_community.chat_models.bedrock",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BedrockChat",
    "ChatPromptAdapter",
]

```

## Overview

This is a Python source file: `bedrock.py`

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

Look for tests in `tests/` directories matching `test_bedrock.py` or `libs_langchain_langchain_classic_chat_models_bedrock_test.py`
