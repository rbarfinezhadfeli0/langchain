# File Documentation: libs/partners/qdrant/langchain_qdrant/sparse_embeddings.py

## File Metadata

- **Path**: `libs/partners/qdrant/langchain_qdrant/sparse_embeddings.py`
- **Filename**: `sparse_embeddings.py`
- **Extension**: `.py`
- **Size**: 1,108 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/langchain_qdrant/sparse_embeddings.py`.

## Original Source

```py
from abc import ABC, abstractmethod

from langchain_core.runnables.config import run_in_executor
from pydantic import BaseModel, Field


class SparseVector(BaseModel, extra="forbid"):
    """Sparse vector structure."""

    indices: list[int] = Field(..., description="indices must be unique")
    values: list[float] = Field(
        ..., description="values and indices must be the same length"
    )


class SparseEmbeddings(ABC):
    """An interface for sparse embedding models to use with Qdrant."""

    @abstractmethod
    def embed_documents(self, texts: list[str]) -> list[SparseVector]:
        """Embed search docs."""

    @abstractmethod
    def embed_query(self, text: str) -> SparseVector:
        """Embed query text."""

    async def aembed_documents(self, texts: list[str]) -> list[SparseVector]:
        """Asynchronous Embed search docs."""
        return await run_in_executor(None, self.embed_documents, texts)

    async def aembed_query(self, text: str) -> SparseVector:
        """Asynchronous Embed query text."""
        return await run_in_executor(None, self.embed_query, text)

```

## High-Level Overview

**File**: `libs/partners/qdrant/langchain_qdrant/sparse_embeddings.py`

This file contains 34 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `abc import ABC, abstractmethod`
- `langchain_core.runnables.config import run_in_executor`
- `pydantic import BaseModel, Field`

#### Classes

This file defines the following classes:

- `SparseVector`
- `SparseEmbeddings`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/qdrant/langchain_qdrant/sparse_embeddings.py](../../../../libs/partners/qdrant/langchain_qdrant/sparse_embeddings.py)
- **Keyword Index**: [sparse_embeddings.py_kw.md](./sparse_embeddings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

