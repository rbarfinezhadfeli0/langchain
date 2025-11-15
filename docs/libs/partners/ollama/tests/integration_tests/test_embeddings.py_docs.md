# File Documentation: libs/partners/ollama/tests/integration_tests/test_embeddings.py

## File Metadata

- **Path**: `libs/partners/ollama/tests/integration_tests/test_embeddings.py`
- **Filename**: `test_embeddings.py`
- **Extension**: `.py`
- **Size**: 495 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/ollama/tests/integration_tests/test_embeddings.py`.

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

## High-Level Overview

**File**: `libs/partners/ollama/tests/integration_tests/test_embeddings.py`

This file contains 20 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `langchain_tests.integration_tests import EmbeddingsIntegrationTests`
- `langchain_ollama.embeddings import OllamaEmbeddings`

#### Classes

This file defines the following classes:

- `TestOllamaEmbeddings`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/ollama/tests/integration_tests/test_embeddings.py](../../../../../libs/partners/ollama/tests/integration_tests/test_embeddings.py)
- **Keyword Index**: [test_embeddings.py_kw.md](./test_embeddings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

