# Documentation: infinity.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/embeddings/infinity.py`
- **Type**: .py
- **Size**: 903 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.embeddings import InfinityEmbeddings
    from langchain_community.embeddings.infinity import (
        TinyAsyncOpenAIInfinityEmbeddingClient,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "InfinityEmbeddings": "langchain_community.embeddings",
    "TinyAsyncOpenAIInfinityEmbeddingClient": "langchain_community.embeddings.infinity",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "InfinityEmbeddings",
    "TinyAsyncOpenAIInfinityEmbeddingClient",
]

```

## Overview

This is a Python source file: `infinity.py`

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

Look for tests in `tests/` directories matching `test_infinity.py` or `libs_langchain_langchain_classic_embeddings_infinity_test.py`
