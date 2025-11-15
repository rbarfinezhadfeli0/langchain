# Documentation: pgembedding.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/pgembedding.py`
- **Type**: .py
- **Size**: 1050 bytes
- **Lines**: 37

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores import PGEmbedding
    from langchain_community.vectorstores.pgembedding import (
        CollectionStore,
        EmbeddingStore,
        QueryResult,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "CollectionStore": "langchain_community.vectorstores.pgembedding",
    "EmbeddingStore": "langchain_community.vectorstores.pgembedding",
    "QueryResult": "langchain_community.vectorstores.pgembedding",
    "PGEmbedding": "langchain_community.vectorstores",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "CollectionStore",
    "EmbeddingStore",
    "PGEmbedding",
    "QueryResult",
]

```

## Overview

This is a Python source file: `pgembedding.py`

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

Look for tests in `tests/` directories matching `test_pgembedding.py` or `libs_langchain_langchain_classic_vectorstores_pgembedding_test.py`
