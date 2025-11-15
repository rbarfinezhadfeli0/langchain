# Documentation: test_embeddings.py

## File Metadata

- **Path**: `libs/partners/nomic/tests/integration_tests/test_embeddings.py`
- **Type**: .py
- **Size**: 936 bytes
- **Lines**: 30

## Original Source

```py
"""Test Nomic embeddings."""

from langchain_nomic.embeddings import NomicEmbeddings


def test_langchain_nomic_embedding_documents() -> None:
    """Test nomic embeddings."""
    documents = ["foo bar"]
    embedding = NomicEmbeddings(model="nomic-embed-text-v1")
    output = embedding.embed_documents(documents)
    assert len(output) == 1
    assert len(output[0]) > 0


def test_langchain_nomic_embedding_query() -> None:
    """Test nomic embeddings."""
    document = "foo bar"
    embedding = NomicEmbeddings(model="nomic-embed-text-v1")
    output = embedding.embed_query(document)
    assert len(output) > 0


def test_langchain_nomic_embedding_dimensionality() -> None:
    """Test nomic embeddings."""
    documents = ["foo bar"]
    embedding = NomicEmbeddings(model="nomic-embed-text-v1.5", dimensionality=256)
    output = embedding.embed_documents(documents)
    assert len(output) == 1
    assert len(output[0]) == 256

```

## Overview

This is a Python source file: `test_embeddings.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test Nomic embeddings.

## Detailed Analysis

### Functions

#### `test_langchain_nomic_embedding_documents()`
- Returns: `None`

#### `test_langchain_nomic_embedding_query()`
- Returns: `None`

#### `test_langchain_nomic_embedding_dimensionality()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
