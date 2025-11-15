# Documentation: test_base_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/embeddings/test_base_standard.py`
- **Type**: .py
- **Size**: 916 bytes
- **Lines**: 31

## Original Source

```py
"""Standard LangChain interface tests"""

from langchain_core.embeddings import Embeddings
from langchain_tests.unit_tests.embeddings import EmbeddingsUnitTests

from langchain_openai import OpenAIEmbeddings


class TestOpenAIStandard(EmbeddingsUnitTests):
    @property
    def embeddings_class(self) -> type[Embeddings]:
        return OpenAIEmbeddings

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "OPENAI_API_KEY": "api_key",
                "OPENAI_ORG_ID": "org_id",
                "OPENAI_API_BASE": "api_base",
                "OPENAI_PROXY": "https://proxy.com",
            },
            {},
            {
                "openai_api_key": "api_key",
                "openai_organization": "org_id",
                "openai_api_base": "api_base",
                "openai_proxy": "https://proxy.com",
            },
        )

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
- Inherits from: `EmbeddingsUnitTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
