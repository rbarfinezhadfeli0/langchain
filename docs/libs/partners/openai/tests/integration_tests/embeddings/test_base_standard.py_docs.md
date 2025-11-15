# File Documentation: libs/partners/openai/tests/integration_tests/embeddings/test_base_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/integration_tests/embeddings/test_base_standard.py`
- **Filename**: `test_base_standard.py`
- **Extension**: `.py`
- **Size**: 507 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/integration_tests/embeddings/test_base_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests"""

from langchain_core.embeddings import Embeddings
from langchain_tests.integration_tests.embeddings import EmbeddingsIntegrationTests

from langchain_openai import OpenAIEmbeddings


class TestOpenAIStandard(EmbeddingsIntegrationTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return OpenAIEmbeddings

    @property
    def embedding_model_params(self) -> dict:
        return {"model": "text-embedding-3-small", "dimensions": 128}

```

## High-Level Overview

**File**: `libs/partners/openai/tests/integration_tests/embeddings/test_base_standard.py`

This file contains 17 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings import Embeddings`
- `langchain_tests.integration_tests.embeddings import EmbeddingsIntegrationTests`
- `langchain_openai import OpenAIEmbeddings`

#### Classes

This file defines the following classes:

- `TestOpenAIStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/openai/tests/integration_tests/embeddings/test_base_standard.py](../../../../../../libs/partners/openai/tests/integration_tests/embeddings/test_base_standard.py)
- **Keyword Index**: [test_base_standard.py_kw.md](./test_base_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

