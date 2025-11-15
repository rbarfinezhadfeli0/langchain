# Documentation: amazon_api_gateway.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/amazon_api_gateway.py`
- **Type**: .py
- **Size**: 631 bytes
- **Lines**: 24

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms import AmazonAPIGateway

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"AmazonAPIGateway": "langchain_community.llms"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AmazonAPIGateway",
]

```

## Overview

This is a Python source file: `amazon_api_gateway.py`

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

Look for tests in `tests/` directories matching `test_amazon_api_gateway.py` or `libs_langchain_langchain_classic_llms_amazon_api_gateway_test.py`
