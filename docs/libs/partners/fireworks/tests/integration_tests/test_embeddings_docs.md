# Documentation: test_embeddings.py

## File Metadata

- **Path**: `libs/partners/fireworks/tests/integration_tests/test_embeddings.py`
- **Type**: .py
- **Size**: 690 bytes
- **Lines**: 21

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

## Overview

This is a Python source file: `test_embeddings.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test Fireworks embeddings.

## Detailed Analysis

### Functions

#### `test_langchain_fireworks_embedding_documents()`
- Returns: `None`

#### `test_langchain_fireworks_embedding_query()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
