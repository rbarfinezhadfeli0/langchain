# File Documentation: libs/langchain/langchain_classic/embeddings/localai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/embeddings/localai.py`
- **Filename**: `localai.py`
- **Extension**: `.py`
- **Size**: 646 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/embeddings/localai.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.embeddings import LocalAIEmbeddings

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"LocalAIEmbeddings": "langchain_community.embeddings"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "LocalAIEmbeddings",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/embeddings/localai.py`

This file contains 24 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/embeddings/localai.py](../../../../libs/langchain/langchain_classic/embeddings/localai.py)
- **Keyword Index**: [localai.py_kw.md](./localai.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

