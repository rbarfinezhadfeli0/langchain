# File Documentation: libs/standard-tests/tests/unit_tests/test_embeddings.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_embeddings.py`
- **Filename**: `test_embeddings.py`
- **Extension**: `.py`
- **Size**: 745 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/tests/unit_tests/test_embeddings.py`.

## Original Source

```py
from langchain_core.embeddings import DeterministicFakeEmbedding, Embeddings

from langchain_tests.integration_tests import EmbeddingsIntegrationTests
from langchain_tests.unit_tests import EmbeddingsUnitTests


class TestFakeEmbeddingsUnit(EmbeddingsUnitTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return DeterministicFakeEmbedding

    @property
    def embedding_model_params(self) -> dict:
        return {"size": 6}  # embedding dimension


class TestFakeEmbeddingsIntegration(EmbeddingsIntegrationTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return DeterministicFakeEmbedding

    @property
    def embedding_model_params(self) -> dict:
        return {"size": 6}

```

## High-Level Overview

**File**: `libs/standard-tests/tests/unit_tests/test_embeddings.py`

This file contains 25 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings import DeterministicFakeEmbedding, Embeddings`
- `langchain_tests.integration_tests import EmbeddingsIntegrationTests`
- `langchain_tests.unit_tests import EmbeddingsUnitTests`

#### Classes

This file defines the following classes:

- `TestFakeEmbeddingsUnit`
- `TestFakeEmbeddingsIntegration`

## Related Files

- **Source**: [libs/standard-tests/tests/unit_tests/test_embeddings.py](../../../../libs/standard-tests/tests/unit_tests/test_embeddings.py)
- **Keyword Index**: [test_embeddings.py_kw.md](./test_embeddings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

