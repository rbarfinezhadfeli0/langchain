# Documentation: test_base_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/integration_tests/embeddings/test_base_standard.py`
- **Type**: .py
- **Size**: 507 bytes
- **Lines**: 17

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

## Overview

This is a Python source file: `test_base_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Standard LangChain interface tests

## Detailed Analysis

### Classes

#### `TestOpenAIStandard`
- Inherits from: `EmbeddingsIntegrationTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
