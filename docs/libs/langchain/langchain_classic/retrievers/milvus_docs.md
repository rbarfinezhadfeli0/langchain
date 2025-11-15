# Documentation: milvus.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/milvus.py`
- **Type**: .py
- **Size**: 804 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.retrievers import MilvusRetriever
    from langchain_community.retrievers.milvus import MilvusRetreiver

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "MilvusRetriever": "langchain_community.retrievers",
    "MilvusRetreiver": "langchain_community.retrievers.milvus",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "MilvusRetreiver",
    "MilvusRetriever",
]

```

## Overview

This is a Python source file: `milvus.py`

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

Look for tests in `tests/` directories matching `test_milvus.py` or `libs_langchain_langchain_classic_retrievers_milvus_test.py`
