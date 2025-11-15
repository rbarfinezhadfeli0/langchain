# Documentation: base.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/redis/base.py`
- **Type**: .py
- **Size**: 964 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores import Redis
    from langchain_community.vectorstores.redis.base import (
        RedisVectorStoreRetriever,
        check_index_exists,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "check_index_exists": "langchain_community.vectorstores.redis.base",
    "Redis": "langchain_community.vectorstores",
    "RedisVectorStoreRetriever": "langchain_community.vectorstores.redis.base",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Redis",
    "RedisVectorStoreRetriever",
    "check_index_exists",
]

```

## Overview

This is a Python source file: `base.py`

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

Look for tests in `tests/` directories matching `test_base.py` or `libs_langchain_langchain_classic_vectorstores_redis_base_test.py`
