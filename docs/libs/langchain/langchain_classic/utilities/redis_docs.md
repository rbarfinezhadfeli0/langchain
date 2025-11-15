# Documentation: redis.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/utilities/redis.py`
- **Type**: .py
- **Size**: 897 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.utilities.redis import (
        TokenEscaper,
        check_redis_module_exist,
        get_client,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "TokenEscaper": "langchain_community.utilities.redis",
    "check_redis_module_exist": "langchain_community.utilities.redis",
    "get_client": "langchain_community.utilities.redis",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "TokenEscaper",
    "check_redis_module_exist",
    "get_client",
]

```

## Overview

This is a Python source file: `redis.py`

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

Look for tests in `tests/` directories matching `test_redis.py` or `libs_langchain_langchain_classic_utilities_redis_test.py`
