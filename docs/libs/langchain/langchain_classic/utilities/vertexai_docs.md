# Documentation: vertexai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/utilities/vertexai.py`
- **Type**: .py
- **Size**: 1064 bytes
- **Lines**: 37

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.utilities.vertexai import (
        create_retry_decorator,
        get_client_info,
        init_vertexai,
        raise_vertex_import_error,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "create_retry_decorator": "langchain_community.utilities.vertexai",
    "raise_vertex_import_error": "langchain_community.utilities.vertexai",
    "init_vertexai": "langchain_community.utilities.vertexai",
    "get_client_info": "langchain_community.utilities.vertexai",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "create_retry_decorator",
    "get_client_info",
    "init_vertexai",
    "raise_vertex_import_error",
]

```

## Overview

This is a Python source file: `vertexai.py`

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

Look for tests in `tests/` directories matching `test_vertexai.py` or `libs_langchain_langchain_classic_utilities_vertexai_test.py`
