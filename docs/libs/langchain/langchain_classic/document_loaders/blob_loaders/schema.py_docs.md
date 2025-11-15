# File Documentation: libs/langchain/langchain_classic/document_loaders/blob_loaders/schema.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/blob_loaders/schema.py`
- **Filename**: `schema.py`
- **Extension**: `.py`
- **Size**: 672 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/document_loaders/blob_loaders/schema.py`.

## Original Source

```py
from typing import Any

from langchain_core.document_loaders import Blob, BlobLoader

from langchain_classic._api import create_importer

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "Blob": "langchain_community.document_loaders",
    "BlobLoader": "langchain_community.document_loaders",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Blob",
    "BlobLoader",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/document_loaders/blob_loaders/schema.py`

This file contains 27 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.document_loaders import Blob, BlobLoader`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/document_loaders/blob_loaders/schema.py](../../../../../libs/langchain/langchain_classic/document_loaders/blob_loaders/schema.py)
- **Keyword Index**: [schema.py_kw.md](./schema.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

