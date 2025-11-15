# Documentation: openapi_utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/openapi/utils/openapi_utils.py`
- **Type**: .py
- **Size**: 842 bytes
- **Lines**: 31

## Original Source

```py
"""Utility functions for parsing an OpenAPI spec. Kept for backwards compat."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import OpenAPISpec
    from langchain_community.utilities.openapi import HTTPVerb

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "HTTPVerb": "langchain_community.utilities.openapi",
    "OpenAPISpec": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "HTTPVerb",
    "OpenAPISpec",
]

```

## Overview

This is a Python source file: `openapi_utils.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Utility functions for parsing an OpenAPI spec. Kept for backwards compat.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_openapi_utils.py` or `libs_langchain_langchain_classic_tools_openapi_utils_openapi_utils_test.py`
