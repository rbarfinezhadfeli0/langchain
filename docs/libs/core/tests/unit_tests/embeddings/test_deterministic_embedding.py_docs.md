# File Documentation: libs/core/tests/unit_tests/embeddings/test_deterministic_embedding.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/embeddings/test_deterministic_embedding.py`
- **Filename**: `test_deterministic_embedding.py`
- **Extension**: `.py`
- **Size**: 726 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/embeddings/test_deterministic_embedding.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/embeddings/test_deterministic_embedding.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings import DeterministicFakeEmbedding`

#### Functions

This file defines the following functions:

- `test_deterministic_fake_embeddings()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/embeddings/test_deterministic_embedding.py](../../../../../libs/core/tests/unit_tests/embeddings/test_deterministic_embedding.py)
- **Keyword Index**: [test_deterministic_embedding.py_kw.md](./test_deterministic_embedding.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

