# Documentation: bm25.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/bm25.py`
- **Type**: .py
- **Size**: 827 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.retrievers import BM25Retriever
    from langchain_community.retrievers.bm25 import default_preprocessing_func

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "default_preprocessing_func": "langchain_community.retrievers.bm25",
    "BM25Retriever": "langchain_community.retrievers",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BM25Retriever",
    "default_preprocessing_func",
]

```

## Overview

This is a Python source file: `bm25.py`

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

Look for tests in `tests/` directories matching `test_bm25.py` or `libs_langchain_langchain_classic_retrievers_bm25_test.py`
