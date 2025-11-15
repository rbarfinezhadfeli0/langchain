# Documentation: test_embeddings.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_embeddings.py`
- **Type**: .py
- **Size**: 498 bytes
- **Lines**: 17

## Original Source

```py
"""Test __ModuleName__ embeddings."""

from typing import Type

from __module_name__.embeddings import __ModuleName__Embeddings
from langchain_tests.integration_tests import EmbeddingsIntegrationTests


class TestParrotLinkEmbeddingsIntegration(EmbeddingsIntegrationTests):
    @property
    def embeddings_class(self) -> Type[__ModuleName__Embeddings]:
        return __ModuleName__Embeddings

    @property
    def embedding_model_params(self) -> dict:
        return {"model": "nest-embed-001"}

```

## Overview

This is a Python source file: `test_embeddings.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test __ModuleName__ embeddings.

## Detailed Analysis

### Classes

#### `TestParrotLinkEmbeddingsIntegration`
- Inherits from: `EmbeddingsIntegrationTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
