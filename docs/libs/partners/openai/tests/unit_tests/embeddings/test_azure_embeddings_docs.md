# Documentation: test_azure_embeddings.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/embeddings/test_azure_embeddings.py`
- **Type**: .py
- **Size**: 1021 bytes
- **Lines**: 29

## Original Source

```py
import os
from unittest import mock

from langchain_openai import AzureOpenAIEmbeddings


def test_initialize_azure_openai() -> None:
    embeddings = AzureOpenAIEmbeddings(  # type: ignore[call-arg]
        model="text-embedding-large",
        api_key="xyz",  # type: ignore[arg-type]
        azure_endpoint="my-base-url",
        azure_deployment="35-turbo-dev",
        openai_api_version="2023-05-15",
    )
    assert embeddings.model == "text-embedding-large"


def test_initialize_azure_openai_with_base_set() -> None:
    with mock.patch.dict(os.environ, {"OPENAI_API_BASE": "https://api.openai.com"}):
        embeddings = AzureOpenAIEmbeddings(  # type: ignore[call-arg, call-arg]
            model="text-embedding-large",
            api_key="xyz",  # type: ignore[arg-type]
            azure_endpoint="my-base-url",
            azure_deployment="35-turbo-dev",
            openai_api_version="2023-05-15",
            openai_api_base=None,
        )
        assert embeddings.model == "text-embedding-large"

```

## Overview

This is a Python source file: `test_azure_embeddings.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_initialize_azure_openai()`
- Returns: `None`

#### `test_initialize_azure_openai_with_base_set()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
