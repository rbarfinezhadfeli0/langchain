# File Documentation: libs/partners/openai/tests/unit_tests/embeddings/test_azure_embeddings.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/embeddings/test_azure_embeddings.py`
- **Filename**: `test_azure_embeddings.py`
- **Extension**: `.py`
- **Size**: 1,021 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/embeddings/test_azure_embeddings.py`.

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

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/embeddings/test_azure_embeddings.py`

This file contains 29 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `unittest import mock`
- `langchain_openai import AzureOpenAIEmbeddings`

#### Functions

This file defines the following functions:

- `test_initialize_azure_openai()`
- `test_initialize_azure_openai_with_base_set()`

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/embeddings/test_azure_embeddings.py](../../../../../../libs/partners/openai/tests/unit_tests/embeddings/test_azure_embeddings.py)
- **Keyword Index**: [test_azure_embeddings.py_kw.md](./test_azure_embeddings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

