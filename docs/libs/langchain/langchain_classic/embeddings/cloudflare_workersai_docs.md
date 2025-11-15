# Documentation: cloudflare_workersai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/embeddings/cloudflare_workersai.py`
- **Type**: .py
- **Size**: 764 bytes
- **Lines**: 30

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.embeddings.cloudflare_workersai import (
        CloudflareWorkersAIEmbeddings,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "CloudflareWorkersAIEmbeddings": (
        "langchain_community.embeddings.cloudflare_workersai"
    ),
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "CloudflareWorkersAIEmbeddings",
]

```

## Overview

This is a Python source file: `cloudflare_workersai.py`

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

Look for tests in `tests/` directories matching `test_cloudflare_workersai.py` or `libs_langchain_langchain_classic_embeddings_cloudflare_workersai_test.py`
