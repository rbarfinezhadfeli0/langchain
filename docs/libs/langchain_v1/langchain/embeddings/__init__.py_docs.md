# File Documentation: libs/langchain_v1/langchain/embeddings/__init__.py

## File Metadata

- **Path**: `libs/langchain_v1/langchain/embeddings/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 586 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/langchain/embeddings/__init__.py`.

## Original Source

```py
"""Embeddings models.

!!! warning "Modules moved"
    With the release of `langchain 1.0.0`, several embeddings modules were moved to
    `langchain-classic`, such as `CacheBackedEmbeddings` and all community
    embeddings. See [list](https://github.com/langchain-ai/langchain/blob/bdf1cd383ce36dc18381a3bf3fb0a579337a32b5/libs/langchain/langchain/embeddings/__init__.py)
    of moved modules to inform your migration.
"""

from langchain_core.embeddings import Embeddings

from langchain.embeddings.base import init_embeddings

__all__ = [
    "Embeddings",
    "init_embeddings",
]

```

## High-Level Overview

**File**: `libs/langchain_v1/langchain/embeddings/__init__.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings import Embeddings`
- `langchain.embeddings.base import init_embeddings`

## Related Files

- **Source**: [libs/langchain_v1/langchain/embeddings/__init__.py](../../../../libs/langchain_v1/langchain/embeddings/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

