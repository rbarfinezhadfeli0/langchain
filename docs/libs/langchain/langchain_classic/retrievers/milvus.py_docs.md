# File Documentation: libs/langchain/langchain_classic/retrievers/milvus.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/milvus.py`
- **Filename**: `milvus.py`
- **Extension**: `.py`
- **Size**: 804 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/retrievers/milvus.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/retrievers/milvus.py`

This file contains 29 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/retrievers/milvus.py](../../../../libs/langchain/langchain_classic/retrievers/milvus.py)
- **Keyword Index**: [milvus.py_kw.md](./milvus.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

