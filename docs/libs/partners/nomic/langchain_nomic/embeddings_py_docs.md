# Documentation: libs/partners/nomic/langchain_nomic/embeddings.py

## File Metadata
- **Path**: `libs/partners/nomic/langchain_nomic/embeddings.py`
- **Type**: .py
- **Size**: 4148 bytes (4.05 KB)
- **Lines**: 150
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Nomic partner integration for LangChain."""

from __future__ import annotations

import os
from typing import Literal, overload

import nomic  # type: ignore[import]
from langchain_core.embeddings import Embeddings
from nomic import embed


class NomicEmbeddings(Embeddings):
    """`NomicEmbeddings` embedding model.

    Example:
        ```python
        from langchain_nomic import NomicEmbeddings

        model = NomicEmbeddings()
        ```
    """

    @overload
    def __init__(
        self,
        *,
        model: str,
        nomic_api_key: str | None = ...,
        dimensionality: int | None = ...,
        inference_mode: Literal["remote"] = ...,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        model: str,
        nomic_api_key: str | None = ...,
        dimensionality: int | None = ...,
        inference_mode: Literal["local", "dynamic"],
        device: str | None = ...,
    ) -> None: ...

    @overload
    def __init__(
        self,
        *,
        model: str,
        nomic_api_key: str | None = ...,
        dimensionality: int | None = ...,
        inference_mode: str,
        device: str | None = ...,
    ) -> None: ...

    def __init__(
        self,
        *,
        model: str,
        nomic_api_key: str | None = None,
        dimensionality: int | None = None,
        inference_mode: str = "remote",
        device: str | None = None,
        vision_model: str | None = None,
    ):
        """Initialize `NomicEmbeddings` model.

        Args:
            model: Model name
            nomic_api_key: Optionally, set the Nomic API key. Uses the `NOMIC_API_KEY`
                environment variable by default.
            dimensionality: The embedding dimension, for use with Matryoshka-capable
                models. Defaults to full-size.
            inference_mode: How to generate embeddings. One of `'remote'`, `'local'`
                (Embed4All), or `'dynamic'` (automatic).
            device: The device to use for local embeddings. Choices include
                `'cpu'`, `'gpu'`, `'nvidia'`, `'amd'`, or a specific device
                name. See the docstring for `GPT4All.__init__` for more info.

                Typically defaults to `'cpu'`.

                !!! warning

                    Do not use on macOS.
            vision_model: The vision model to use for image embeddings.

        """
        _api_key = nomic_api_key or os.environ.get("NOMIC_API_KEY")
        if _api_key:
            nomic.login(_api_key)
        self.model = model
        self.dimensionality = dimensionality
        self.inference_mode = inference_mode
        self.device = device
        self.vision_model = vision_model

    def embed(self, texts: list[str], *, task_type: str) -> list[list[float]]:
        """Embed texts.

        Args:
            texts: List of texts to embed
            task_type: The task type to use when embedding. One of `'search_query'`,
                `'search_document'`, `'classification'`, `'clustering'`

        """
        output = embed.text(
            texts=texts,
            model=self.model,
            task_type=task_type,
            dimensionality=self.dimensionality,
            inference_mode=self.inference_mode,
            device=self.device,
        )
        return output["embeddings"]

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Embed search docs.

        Args:
            texts: List of texts to embed as documents

        """
        return self.embed(
            texts=texts,
            task_type="search_document",
        )

    def embed_query(self, text: str) -> list[float]:
        """Embed query text.

        Args:
            text: Query text

        """
        return self.embed(
            texts=[text],
            task_type="search_query",
        )[0]

    def embed_image(self, uris: list[str]) -> list[list[float]]:
        """Embed images.

        Args:
            uris: List of image URIs to embed
        """
        return embed.image(
            images=uris,
            model=self.vision_model,
        )["embeddings"]

```

---

## High-Level Overview

**Module Description:**
Nomic partner integration for LangChain.

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 8 function definitions

---

## Detailed Walkthrough

### Classes

#### `NomicEmbeddings` (line 13)

`NomicEmbeddings` embedding model.

Example:
    ```python
    from langchain_nomic import NomicEmbeddings

    model = NomicEmbeddings()
    ```

**Methods**: `__init__`, `__init__`, `__init__`, `__init__`, `embed`, `embed_documents`, `embed_query`, `embed_image`

### Functions

#### `__init__(self)` (line 25)

#### `__init__(self)` (line 35)

#### `__init__(self)` (line 46)

#### `__init__(self)` (line 56)

Initialize `NomicEmbeddings` model.

Args:
    model: Model name
    nomic_api_key: Optionally, set the Nomic API key. Uses the `NOMIC_API_KEY`
        environment variable by default.
    dimensionality: The embedding dimension, for use with Matryoshka-capable
        models. Defaults to full-size.
    inference_mode: How to generate embeddings. One of `'remote'`, `'local'`
        (Embed4All), or `'dynamic'` (automatic).
    device: The device to use for local embeddings. Choices include
     

#### `embed(self, texts)` (line 97)

Embed texts.

Args:
    texts: List of texts to embed
    task_type: The task type to use when embedding. One of `'search_query'`,
        `'search_document'`, `'classification'`, `'clustering'`

#### `embed_documents(self, texts)` (line 116)

Embed search docs.

Args:
    texts: List of texts to embed as documents

#### `embed_query(self, text)` (line 128)

Embed query text.

Args:
    text: Query text

#### `embed_image(self, uris)` (line 140)

Embed images.

Args:
    uris: List of image URIs to embed

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_core.embeddings.Embeddings`
- `nomic`
- `nomic.embed`
- `os`
- `typing.Literal`
- `typing.overload`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/nomic/langchain_nomic/embeddings_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
