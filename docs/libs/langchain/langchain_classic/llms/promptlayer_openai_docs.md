# Documentation: promptlayer_openai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/promptlayer_openai.py`
- **Type**: .py
- **Size**: 750 bytes
- **Lines**: 28

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms import PromptLayerOpenAI, PromptLayerOpenAIChat

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "PromptLayerOpenAI": "langchain_community.llms",
    "PromptLayerOpenAIChat": "langchain_community.llms",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "PromptLayerOpenAI",
    "PromptLayerOpenAIChat",
]

```

## Overview

This is a Python source file: `promptlayer_openai.py`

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

Look for tests in `tests/` directories matching `test_promptlayer_openai.py` or `libs_langchain_langchain_classic_llms_promptlayer_openai_test.py`
