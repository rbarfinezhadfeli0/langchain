# Documentation: test_deterministic_embedding.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/embeddings/test_deterministic_embedding.py`
- **Type**: .py
- **Size**: 726 bytes
- **Lines**: 21

## Original Source

```py
from langchain_core.embeddings import DeterministicFakeEmbedding


def test_deterministic_fake_embeddings() -> None:
    """Test that DeterministicFakeEmbedding is deterministic.

    Test that the deterministic fake embeddings return the same
    embedding vector for the same text.
    """
    fake = DeterministicFakeEmbedding(size=10)
    text = "Hello world!"
    assert fake.embed_query(text) == fake.embed_query(text)
    assert fake.embed_query(text) != fake.embed_query("Goodbye world!")
    assert fake.embed_documents([text, text]) == fake.embed_documents([text, text])
    assert fake.embed_documents([text, text]) != fake.embed_documents(
        [
            text,
            "Goodbye world!",
        ]
    )

```

## Overview

This is a Python source file: `test_deterministic_embedding.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test that DeterministicFakeEmbedding is deterministic.

    Test that the deterministic fake embeddings return the same
    embedding vector for the same text.

## Detailed Analysis

### Functions

#### `test_deterministic_fake_embeddings()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
