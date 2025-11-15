# Documentation: api_models.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/openapi/utils/api_models.py`
- **Type**: .py
- **Size**: 1867 bytes
- **Lines**: 55

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import APIOperation
    from langchain_community.tools.openapi.utils.api_models import (
        INVALID_LOCATION_TEMPL,
        PRIMITIVE_TYPES,
        SCHEMA_TYPE,
        SUPPORTED_LOCATIONS,
        APIProperty,
        APIPropertyBase,
        APIPropertyLocation,
        APIRequestBody,
        APIRequestBodyProperty,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "APIPropertyLocation": "langchain_community.tools.openapi.utils.api_models",
    "APIPropertyBase": "langchain_community.tools.openapi.utils.api_models",
    "APIProperty": "langchain_community.tools.openapi.utils.api_models",
    "APIRequestBodyProperty": "langchain_community.tools.openapi.utils.api_models",
    "APIRequestBody": "langchain_community.tools.openapi.utils.api_models",
    "APIOperation": "langchain_community.tools",
    "INVALID_LOCATION_TEMPL": "langchain_community.tools.openapi.utils.api_models",
    "SCHEMA_TYPE": "langchain_community.tools.openapi.utils.api_models",
    "PRIMITIVE_TYPES": "langchain_community.tools.openapi.utils.api_models",
    "SUPPORTED_LOCATIONS": "langchain_community.tools.openapi.utils.api_models",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "INVALID_LOCATION_TEMPL",
    "PRIMITIVE_TYPES",
    "SCHEMA_TYPE",
    "SUPPORTED_LOCATIONS",
    "APIOperation",
    "APIProperty",
    "APIPropertyBase",
    "APIPropertyLocation",
    "APIRequestBody",
    "APIRequestBodyProperty",
]

```

## Overview

This is a Python source file: `api_models.py`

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

Look for tests in `tests/` directories matching `test_api_models.py` or `libs_langchain_langchain_classic_tools_openapi_utils_api_models_test.py`
