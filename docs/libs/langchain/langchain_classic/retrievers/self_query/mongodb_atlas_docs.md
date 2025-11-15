# Documentation: mongodb_atlas.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/self_query/mongodb_atlas.py`
- **Type**: .py
- **Size**: 722 bytes
- **Lines**: 26

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.query_constructors.mongodb_atlas import (
        MongoDBAtlasTranslator,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "MongoDBAtlasTranslator": "langchain_community.query_constructors.mongodb_atlas",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = ["MongoDBAtlasTranslator"]

```

## Overview

This is a Python source file: `mongodb_atlas.py`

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

Look for tests in `tests/` directories matching `test_mongodb_atlas.py` or `libs_langchain_langchain_classic_retrievers_self_query_mongodb_atlas_test.py`
