# Documentation: pai_eas_endpoint.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chat_models/pai_eas_endpoint.py`
- **Type**: .py
- **Size**: 692 bytes
- **Lines**: 26

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chat_models.pai_eas_endpoint import PaiEasChatEndpoint

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "PaiEasChatEndpoint": "langchain_community.chat_models.pai_eas_endpoint",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "PaiEasChatEndpoint",
]

```

## Overview

This is a Python source file: `pai_eas_endpoint.py`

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

Look for tests in `tests/` directories matching `test_pai_eas_endpoint.py` or `libs_langchain_langchain_classic_chat_models_pai_eas_endpoint_test.py`
