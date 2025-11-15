# File Documentation: libs/partners/fireworks/tests/integration_tests/test_embeddings.py

## File Metadata

- **Path**: `libs/partners/fireworks/tests/integration_tests/test_embeddings.py`
- **Filename**: `test_embeddings.py`
- **Extension**: `.py`
- **Size**: 690 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/fireworks/tests/integration_tests/test_embeddings.py`.

## Original Source

```py
"""Test Fireworks embeddings."""

from langchain_fireworks.embeddings import FireworksEmbeddings


def test_langchain_fireworks_embedding_documents() -> None:
    """Test Fireworks hosted embeddings."""
    documents = ["foo bar"]
    embedding = FireworksEmbeddings(model="nomic-ai/nomic-embed-text-v1.5")
    output = embedding.embed_documents(documents)
    assert len(output) == 1
    assert len(output[0]) > 0


def test_langchain_fireworks_embedding_query() -> None:
    """Test Fireworks hosted embeddings."""
    document = "foo bar"
    embedding = FireworksEmbeddings(model="nomic-ai/nomic-embed-text-v1.5")
    output = embedding.embed_query(document)
    assert len(output) > 0

```

## High-Level Overview

**File**: `libs/partners/fireworks/tests/integration_tests/test_embeddings.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_fireworks.embeddings import FireworksEmbeddings`

#### Functions

This file defines the following functions:

- `test_langchain_fireworks_embedding_documents()`
- `test_langchain_fireworks_embedding_query()`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/fireworks/tests/integration_tests/test_embeddings.py](../../../../../libs/partners/fireworks/tests/integration_tests/test_embeddings.py)
- **Keyword Index**: [test_embeddings.py_kw.md](./test_embeddings.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

