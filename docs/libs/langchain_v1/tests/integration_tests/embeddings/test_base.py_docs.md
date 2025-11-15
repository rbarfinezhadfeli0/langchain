# File Documentation: libs/langchain_v1/tests/integration_tests/embeddings/test_base.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/integration_tests/embeddings/test_base.py`
- **Filename**: `test_base.py`
- **Extension**: `.py`
- **Size**: 1,330 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/integration_tests/embeddings/test_base.py`.

## Original Source

```py
"""Test embeddings base module."""

import importlib

import pytest
from langchain_core.embeddings import Embeddings

from langchain.embeddings.base import _SUPPORTED_PROVIDERS, init_embeddings


@pytest.mark.parametrize(
    ("provider", "model"),
    [
        ("openai", "text-embedding-3-large"),
        ("google_vertexai", "text-embedding-gecko@003"),
        ("bedrock", "amazon.titan-embed-text-v1"),
        ("cohere", "embed-english-v2.0"),
    ],
)
async def test_init_embedding_model(provider: str, model: str) -> None:
    package = _SUPPORTED_PROVIDERS[provider]
    try:
        importlib.import_module(package)
    except ImportError:
        pytest.skip(f"Package {package} is not installed")

    model_colon = init_embeddings(f"{provider}:{model}")
    assert isinstance(model_colon, Embeddings)

    model_explicit = init_embeddings(
        model=model,
        provider=provider,
    )
    assert isinstance(model_explicit, Embeddings)

    text = "Hello world"

    embedding_colon = await model_colon.aembed_query(text)
    assert isinstance(embedding_colon, list)
    assert all(isinstance(x, float) for x in embedding_colon)

    embedding_explicit = await model_explicit.aembed_query(text)
    assert isinstance(embedding_explicit, list)
    assert all(isinstance(x, float) for x in embedding_explicit)

```

## High-Level Overview

**File**: `libs/langchain_v1/tests/integration_tests/embeddings/test_base.py`

This file contains 45 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib`
- `pytest`
- `langchain_core.embeddings import Embeddings`
- `langchain.embeddings.base import _SUPPORTED_PROVIDERS, init_embeddings`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain_v1/tests/integration_tests/embeddings/test_base.py](../../../../../libs/langchain_v1/tests/integration_tests/embeddings/test_base.py)
- **Keyword Index**: [test_base.py_kw.md](./test_base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

