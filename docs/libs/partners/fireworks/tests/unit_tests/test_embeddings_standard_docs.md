# Documentation: test_embeddings_standard.py

## File Metadata

- **Path**: `libs/partners/fireworks/tests/unit_tests/test_embeddings_standard.py`
- **Type**: .py
- **Size**: 742 bytes
- **Lines**: 29

## Original Source

```py
"""Standard LangChain interface tests."""

from langchain_core.embeddings import Embeddings
from langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests

from langchain_fireworks import FireworksEmbeddings


class TestFireworksStandard(EmbeddingsUnitTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return FireworksEmbeddings

    @property
    def embeddings_params(self) -> dict:
        return {"api_key": "test_api_key"}

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "FIREWORKS_API_KEY": "api_key",
            },
            {},
            {
                "fireworks_api_key": "api_key",
            },
        )

```

## Overview

This is a Python source file: `test_embeddings_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Standard LangChain interface tests.

## Detailed Analysis

### Classes

#### `TestFireworksStandard`
- Inherits from: `EmbeddingsUnitTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
