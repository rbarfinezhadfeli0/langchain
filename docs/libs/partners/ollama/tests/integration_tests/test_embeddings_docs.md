# Documentation: test_embeddings.py

## File Metadata

- **Path**: `libs/partners/ollama/tests/integration_tests/test_embeddings.py`
- **Type**: .py
- **Size**: 495 bytes
- **Lines**: 20

## Original Source

```py
"""Test Ollama embeddings."""

import os

from langchain_tests.integration_tests import EmbeddingsIntegrationTests

from langchain_ollama.embeddings import OllamaEmbeddings

MODEL_NAME = os.environ.get("OLLAMA_TEST_MODEL", "llama3.1")


class TestOllamaEmbeddings(EmbeddingsIntegrationTests):
    @property
    def embeddings_class(self) -> type[OllamaEmbeddings]:
        return OllamaEmbeddings

    @property
    def embedding_model_params(self) -> dict:
        return {"model": MODEL_NAME}

```

## Overview

This is a Python source file: `test_embeddings.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test Ollama embeddings.

## Detailed Analysis

### Classes

#### `TestOllamaEmbeddings`
- Inherits from: `EmbeddingsIntegrationTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
