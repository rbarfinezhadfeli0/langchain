# Documentation: test_embeddings_standard.py

## File Metadata

- **Path**: `libs/partners/huggingface/tests/integration_tests/test_embeddings_standard.py`
- **Type**: .py
- **Size**: 862 bytes
- **Lines**: 29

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

## Overview

This is a Python source file: `test_embeddings_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test HuggingFace embeddings.

## Detailed Analysis

### Classes

#### `TestHuggingFaceEmbeddings`
- Inherits from: `EmbeddingsIntegrationTests`

#### `TestHuggingFaceEndpointEmbeddings`
- Inherits from: `EmbeddingsIntegrationTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
