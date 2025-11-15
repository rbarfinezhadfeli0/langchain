# Documentation: libs/core/langchain_core/embeddings/fake.py

## File Metadata
- **Path**: `libs/core/langchain_core/embeddings/fake.py`
- **Type**: .py
- **Size**: 3886 bytes (3.79 KB)
- **Lines**: 130
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Module contains a few fake embedding models for testing purposes."""

# Please do not add additional fake embedding model implementations here.
import contextlib
import hashlib

from pydantic import BaseModel
from typing_extensions import override

from langchain_core.embeddings import Embeddings

with contextlib.suppress(ImportError):
    import numpy as np


class FakeEmbeddings(Embeddings, BaseModel):
    """Fake embedding model for unit testing purposes.

    This embedding model creates embeddings by sampling from a normal distribution.

    !!! danger "Toy model"
        Do not use this outside of testing, as it is not a real embedding model.

    Instantiate:
        ```python
        from langchain_core.embeddings import FakeEmbeddings

        embed = FakeEmbeddings(size=100)
        ```

    Embed single text:
        ```python
        input_text = "The meaning of life is 42"
        vector = embed.embed_query(input_text)
        print(vector[:3])
        ```
        ```python
        [-0.700234640213188, -0.581266257710429, -1.1328482266445354]
        ```

    Embed multiple texts:
        ```python
        input_texts = ["Document 1...", "Document 2..."]
        vectors = embed.embed_documents(input_texts)
        print(len(vectors))
        # The first 3 coordinates for the first vector
        print(vectors[0][:3])
        ```
        ```python
        2
        [-0.5670477847544458, -0.31403828652395727, -0.5840547508955257]
        ```
    """

    size: int
    """The size of the embedding vector."""

    def _get_embedding(self) -> list[float]:
        return list(np.random.default_rng().normal(size=self.size))

    @override
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._get_embedding() for _ in texts]

    @override
    def embed_query(self, text: str) -> list[float]:
        return self._get_embedding()


class DeterministicFakeEmbedding(Embeddings, BaseModel):
    """Deterministic fake embedding model for unit testing purposes.

    This embedding model creates embeddings by sampling from a normal distribution
    with a seed based on the hash of the text.

    !!! danger "Toy model"
        Do not use this outside of testing, as it is not a real embedding model.

    Instantiate:
        ```python
        from langchain_core.embeddings import DeterministicFakeEmbedding

        embed = DeterministicFakeEmbedding(size=100)
        ```

    Embed single text:
        ```python
        input_text = "The meaning of life is 42"
        vector = embed.embed_query(input_text)
        print(vector[:3])
        ```
        ```python
        [-0.700234640213188, -0.581266257710429, -1.1328482266445354]
        ```

    Embed multiple texts:
        ```python
        input_texts = ["Document 1...", "Document 2..."]
        vectors = embed.embed_documents(input_texts)
        print(len(vectors))
        # The first 3 coordinates for the first vector
        print(vectors[0][:3])
        ```
        ```python
        2
        [-0.5670477847544458, -0.31403828652395727, -0.5840547508955257]
        ```
    """

    size: int
    """The size of the embedding vector."""

    def _get_embedding(self, seed: int) -> list[float]:
        # set the seed for the random generator
        rng = np.random.default_rng(seed)
        return list(rng.normal(size=self.size))

    @staticmethod
    def _get_seed(text: str) -> int:
        """Get a seed for the random generator, using the hash of the text."""
        return int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16) % 10**8

    @override
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._get_embedding(seed=self._get_seed(_)) for _ in texts]

    @override
    def embed_query(self, text: str) -> list[float]:
        return self._get_embedding(seed=self._get_seed(text))

```

---

## High-Level Overview

**Module Description:**
Module contains a few fake embedding models for testing purposes.

**Summary:**
- **Imports**: 6 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 7 function definitions

---

## Detailed Walkthrough

### Classes

#### `FakeEmbeddings` (line 16)

Fake embedding model for unit testing purposes.

This embedding model creates embeddings by sampling from a normal distribution.

!!! danger "Toy model"
    Do not use this outside of testing, as it is not a real embedding model.

Instantiate:
    ```python
    from langchain_core.embeddings import FakeEmbeddings

    embed = FakeEmbeddings(size=100)
    ```

Embed single text:
    ```python
    input_text = "The meaning of life is 42"
    vector = embed.embed_query(input_text)
    print(vector[

**Methods**: `_get_embedding`, `embed_documents`, `embed_query`

#### `DeterministicFakeEmbedding` (line 70)

Deterministic fake embedding model for unit testing purposes.

This embedding model creates embeddings by sampling from a normal distribution
with a seed based on the hash of the text.

!!! danger "Toy model"
    Do not use this outside of testing, as it is not a real embedding model.

Instantiate:
    ```python
    from langchain_core.embeddings import DeterministicFakeEmbedding

    embed = DeterministicFakeEmbedding(size=100)
    ```

Embed single text:
    ```python
    input_text = "The mea

**Methods**: `_get_embedding`, `_get_seed`, `embed_documents`, `embed_query`

### Functions

#### `_get_embedding(self)` (line 58)

#### `embed_documents(self, texts)` (line 62)

#### `embed_query(self, text)` (line 66)

#### `_get_embedding(self, seed)` (line 113)

#### `_get_seed(text)` (line 119)

Get a seed for the random generator, using the hash of the text.

#### `embed_documents(self, texts)` (line 124)

#### `embed_query(self, text)` (line 128)

### Dependencies

**Imported modules:**
- `contextlib`
- `hashlib`
- `langchain_core.embeddings.Embeddings`
- `numpy`
- `pydantic.BaseModel`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/embeddings/fake_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
