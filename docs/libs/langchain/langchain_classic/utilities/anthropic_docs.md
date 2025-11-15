# Documentation: anthropic.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/utilities/anthropic.py`
- **Type**: .py
- **Size**: 847 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.utilities.anthropic import (
        get_num_tokens_anthropic,
        get_token_ids_anthropic,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "get_num_tokens_anthropic": "langchain_community.utilities.anthropic",
    "get_token_ids_anthropic": "langchain_community.utilities.anthropic",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "get_num_tokens_anthropic",
    "get_token_ids_anthropic",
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

Look for tests in `tests/` directories matching `test_anthropic.py` or `libs_langchain_langchain_classic_utilities_anthropic_test.py`
