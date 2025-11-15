# Documentation: prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/api/openapi/prompts.py`
- **Type**: .py
- **Size**: 803 bytes
- **Lines**: 28

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chains.openapi.prompts import (
        REQUEST_TEMPLATE,
        RESPONSE_TEMPLATE,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "REQUEST_TEMPLATE": "langchain_community.chains.openapi.prompts",
    "RESPONSE_TEMPLATE": "langchain_community.chains.openapi.prompts",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = ["REQUEST_TEMPLATE", "RESPONSE_TEMPLATE"]

```

## Overview

This is a Python source file: `prompts.py`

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

Look for tests in `tests/` directories matching `test_prompts.py` or `libs_langchain_langchain_classic_chains_api_openapi_prompts_test.py`
