# Documentation: sparse_embeddings.py

## File Metadata

- **Path**: `libs/partners/qdrant/langchain_qdrant/sparse_embeddings.py`
- **Type**: .py
- **Size**: 1108 bytes
- **Lines**: 34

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

## Overview

This is a Python source file: `sparse_embeddings.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Sparse vector structure.

## Detailed Analysis

### Classes

#### `SparseVector`
- Inherits from: `BaseModel, extra="forbid"`

#### `SparseEmbeddings`
- Inherits from: `ABC`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_sparse_embeddings.py` or `libs_partners_qdrant_langchain_qdrant_sparse_embeddings_test.py`
