# Documentation: openai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/openai.py`
- **Type**: .py
- **Size**: 893 bytes
- **Lines**: 33

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms import AzureOpenAI, OpenAI, OpenAIChat
    from langchain_community.llms.openai import BaseOpenAI

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "BaseOpenAI": "langchain_community.llms.openai",
    "OpenAI": "langchain_community.llms",
    "AzureOpenAI": "langchain_community.llms",
    "OpenAIChat": "langchain_community.llms",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AzureOpenAI",
    "BaseOpenAI",
    "OpenAI",
    "OpenAIChat",
]

```

## Overview

This is a Python source file: `openai.py`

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

Look for tests in `tests/` directories matching `test_openai.py` or `libs_langchain_langchain_classic_llms_openai_test.py`
