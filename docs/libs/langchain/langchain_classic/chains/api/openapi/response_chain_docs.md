# Documentation: response_chain.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/api/openapi/response_chain.py`
- **Type**: .py
- **Size**: 974 bytes
- **Lines**: 30

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chains.openapi.response_chain import (
        RESPONSE_TEMPLATE,
        APIResponderChain,
        APIResponderOutputParser,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "APIResponderChain": "langchain_community.chains.openapi.response_chain",
    "APIResponderOutputParser": "langchain_community.chains.openapi.response_chain",
    "RESPONSE_TEMPLATE": "langchain_community.chains.openapi.response_chain",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = ["RESPONSE_TEMPLATE", "APIResponderChain", "APIResponderOutputParser"]

```

## Overview

This is a Python source file: `response_chain.py`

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

Look for tests in `tests/` directories matching `test_response_chain.py` or `libs_langchain_langchain_classic_chains_api_openapi_response_chain_test.py`
