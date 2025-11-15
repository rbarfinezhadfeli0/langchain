# Documentation: anthropic.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chat_models/anthropic.py`
- **Type**: .py
- **Size**: 859 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chat_models.anthropic import (
        ChatAnthropic,
        convert_messages_to_prompt_anthropic,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "convert_messages_to_prompt_anthropic": "langchain_community.chat_models.anthropic",
    "ChatAnthropic": "langchain_community.chat_models.anthropic",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "ChatAnthropic",
    "convert_messages_to_prompt_anthropic",
]

```

## Overview

This is a Python source file: `anthropic.py`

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

Look for tests in `tests/` directories matching `test_anthropic.py` or `libs_langchain_langchain_classic_chat_models_anthropic_test.py`
