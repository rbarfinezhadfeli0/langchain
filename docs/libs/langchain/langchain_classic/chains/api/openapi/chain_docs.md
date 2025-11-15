# Documentation: chain.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/api/openapi/chain.py`
- **Type**: .py
- **Size**: 675 bytes
- **Lines**: 24

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chains.openapi.chain import OpenAPIEndpointChain

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "OpenAPIEndpointChain": "langchain_community.chains.openapi.chain",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = ["OpenAPIEndpointChain"]

```

## Overview

This is a Python source file: `chain.py`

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

Look for tests in `tests/` directories matching `test_chain.py` or `libs_langchain_langchain_classic_chains_api_openapi_chain_test.py`
