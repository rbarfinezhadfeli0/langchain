# Documentation: elastic_search_bm25.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/elastic_search_bm25.py`
- **Type**: .py
- **Size**: 673 bytes
- **Lines**: 24

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.retrievers import ElasticSearchBM25Retriever

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"ElasticSearchBM25Retriever": "langchain_community.retrievers"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "ElasticSearchBM25Retriever",
]

```

## Overview

This is a Python source file: `elastic_search_bm25.py`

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

Look for tests in `tests/` directories matching `test_elastic_search_bm25.py` or `libs_langchain_langchain_classic_retrievers_elastic_search_bm25_test.py`
