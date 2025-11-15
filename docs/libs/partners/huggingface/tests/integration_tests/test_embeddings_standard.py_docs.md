# File Documentation: libs/partners/huggingface/tests/integration_tests/test_embeddings_standard.py

## File Metadata

- **Path**: `libs/partners/huggingface/tests/integration_tests/test_embeddings_standard.py`
- **Filename**: `test_embeddings_standard.py`
- **Extension**: `.py`
- **Size**: 862 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/huggingface/tests/integration_tests/test_embeddings_standard.py`.

## Original Source

```py
"""Test HuggingFace embeddings."""

from langchain_tests.integration_tests import EmbeddingsIntegrationTests

from langchain_huggingface.embeddings import (
    HuggingFaceEmbeddings,
    HuggingFaceEndpointEmbeddings,
)


class TestHuggingFaceEmbeddings(EmbeddingsIntegrationTests):
    @property
    def embeddings_class(self) -> type[HuggingFaceEmbeddings]:
        return HuggingFaceEmbeddings

    @property
    def embedding_model_params(self) -> dict:
        return {"model_name": "sentence-transformers/all-mpnet-base-v2"}


class TestHuggingFaceEndpointEmbeddings(EmbeddingsIntegrationTests):
    @property
    def embeddings_class(self) -> type[HuggingFaceEndpointEmbeddings]:
        return HuggingFaceEndpointEmbeddings

    @property
    def embedding_model_params(self) -> dict:
        return {"model": "sentence-transformers/all-mpnet-base-v2"}

```

## High-Level Overview

**File**: `libs/partners/huggingface/tests/integration_tests/test_embeddings_standard.py`

This file contains 29 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_tests.integration_tests import EmbeddingsIntegrationTests`
- `langchain_huggingface.embeddings import (`

#### Classes

This file defines the following classes:

- `TestHuggingFaceEmbeddings`
- `TestHuggingFaceEndpointEmbeddings`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/huggingface/tests/integration_tests/test_embeddings_standard.py](../../../../../libs/partners/huggingface/tests/integration_tests/test_embeddings_standard.py)
- **Keyword Index**: [test_embeddings_standard.py_kw.md](./test_embeddings_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

