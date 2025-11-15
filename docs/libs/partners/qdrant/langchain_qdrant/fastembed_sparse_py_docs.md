# Documentation: libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

## File Metadata
- **Path**: `libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py`
- **Type**: .py
- **Size**: 3190 bytes (3.12 KB)
- **Lines**: 85
- **Last Modified**: 1763196665.0

---

## Original Source

```py
from __future__ import annotations

from typing import TYPE_CHECKING, Any

from langchain_qdrant.sparse_embeddings import SparseEmbeddings, SparseVector

if TYPE_CHECKING:
    from collections.abc import Sequence


class FastEmbedSparse(SparseEmbeddings):
    """An interface for sparse embedding models to use with Qdrant."""

    def __init__(
        self,
        model_name: str = "Qdrant/bm25",
        batch_size: int = 256,
        cache_dir: str | None = None,
        threads: int | None = None,
        providers: Sequence[Any] | None = None,
        parallel: int | None = None,
        **kwargs: Any,
    ) -> None:
        """Sparse encoder implementation using FastEmbed.

        Uses [FastEmbed](https://qdrant.github.io/fastembed/) for sparse text
        embeddings.
        For a list of available models, see [the Qdrant docs](https://qdrant.github.io/fastembed/examples/Supported_Models/).

        Args:
            model_name (str): The name of the model to use.
            batch_size (int): Batch size for encoding.
            cache_dir (str, optional): The path to the model cache directory.\
                Can also be set using the\
                `FASTEMBED_CACHE_PATH` env variable.
            threads (int, optional): The number of threads onnxruntime session can use.
            providers (Sequence[Any], optional): List of ONNX execution providers.\
            parallel (int, optional): If `>1`, data-parallel encoding will be used, r\
                Recommended for encoding of large datasets.\
                If `0`, use all available cores.\
                If `None`, don't use data-parallel processing,\
                use default onnxruntime threading instead.\

            kwargs: Additional options to pass to `fastembed.SparseTextEmbedding`

        Raises:
            ValueError: If the `model_name` is not supported in `SparseTextEmbedding`.
        """
        try:
            from fastembed import (  # type: ignore[import-not-found] # noqa: PLC0415
                SparseTextEmbedding,
            )
        except ImportError as err:
            msg = (
                "The 'fastembed' package is not installed. "
                "Please install it with "
                "`pip install fastembed` or `pip install fastembed-gpu`."
            )
            raise ValueError(msg) from err
        self._batch_size = batch_size
        self._parallel = parallel
        self._model = SparseTextEmbedding(
            model_name=model_name,
            cache_dir=cache_dir,
            threads=threads,
            providers=providers,
            **kwargs,
        )

    def embed_documents(self, texts: list[str]) -> list[SparseVector]:
        results = self._model.embed(
            texts, batch_size=self._batch_size, parallel=self._parallel
        )
        return [
            SparseVector(indices=result.indices.tolist(), values=result.values.tolist())
            for result in results
        ]

    def embed_query(self, text: str) -> SparseVector:
        result = next(self._model.query_embed(text))

        return SparseVector(
            indices=result.indices.tolist(), values=result.values.tolist()
        )

```

---

## High-Level Overview

**Module Description:**
An interface for sparse embedding models to use with Qdrant.

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Classes

#### `FastEmbedSparse` (line 11)

An interface for sparse embedding models to use with Qdrant.

**Methods**: `__init__`, `embed_documents`, `embed_query`

### Functions

#### `__init__(self, model_name, batch_size, cache_dir, threads, providers, parallel)` (line 14)

Sparse encoder implementation using FastEmbed.

Uses [FastEmbed](https://qdrant.github.io/fastembed/) for sparse text
embeddings.
For a list of available models, see [the Qdrant docs](https://qdrant.github.io/fastembed/examples/Supported_Models/).

Args:
    model_name (str): The name of the model to use.
    batch_size (int): Batch size for encoding.
    cache_dir (str, optional): The path to the model cache directory.                Can also be set using the                `FASTEMBED_CACHE_PAT

#### `embed_documents(self, texts)` (line 70)

#### `embed_query(self, text)` (line 79)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Sequence`
- `fastembed.SparseTextEmbedding`
- `langchain_qdrant.sparse_embeddings.SparseEmbeddings`
- `langchain_qdrant.sparse_embeddings.SparseVector`
- `typing.Any`
- `typing.TYPE_CHECKING`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/qdrant/langchain_qdrant/fastembed_sparse_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
