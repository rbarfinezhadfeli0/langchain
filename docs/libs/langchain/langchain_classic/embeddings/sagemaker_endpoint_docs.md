# Documentation: sagemaker_endpoint.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/embeddings/sagemaker_endpoint.py`
- **Type**: .py
- **Size**: 908 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.embeddings import SagemakerEndpointEmbeddings
    from langchain_community.embeddings.sagemaker_endpoint import (
        EmbeddingsContentHandler,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "EmbeddingsContentHandler": "langchain_community.embeddings.sagemaker_endpoint",
    "SagemakerEndpointEmbeddings": "langchain_community.embeddings",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "EmbeddingsContentHandler",
    "SagemakerEndpointEmbeddings",
]

```

## Overview

This is a Python source file: `sagemaker_endpoint.py`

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

Look for tests in `tests/` directories matching `test_sagemaker_endpoint.py` or `libs_langchain_langchain_classic_embeddings_sagemaker_endpoint_test.py`
