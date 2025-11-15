# Documentation: test_from_existing_collection.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/test_from_existing_collection.py`
- **Type**: .py
- **Size**: 1203 bytes
- **Lines**: 38

## Original Source

```py
import tempfile
import uuid

import pytest  # type: ignore[import-not-found]

from langchain_qdrant import Qdrant
from tests.integration_tests.common import ConsistentFakeEmbeddings


@pytest.mark.parametrize("vector_name", ["custom-vector"])
def test_qdrant_from_existing_collection_uses_same_collection(vector_name: str) -> None:
    """Test if the Qdrant.from_existing_collection reuses the same collection."""
    from qdrant_client import QdrantClient

    collection_name = uuid.uuid4().hex
    with tempfile.TemporaryDirectory() as tmpdir:
        docs = ["foo"]
        qdrant = Qdrant.from_texts(
            docs,
            embedding=ConsistentFakeEmbeddings(),
            path=str(tmpdir),
            collection_name=collection_name,
            vector_name=vector_name,
        )
        del qdrant

        qdrant = Qdrant.from_existing_collection(
            embedding=ConsistentFakeEmbeddings(),
            path=str(tmpdir),
            collection_name=collection_name,
            vector_name=vector_name,
        )
        qdrant.add_texts(["baz", "bar"])
        del qdrant

        client = QdrantClient(path=str(tmpdir))
        assert client.count(collection_name).count == 3

```

## Overview

This is a Python source file: `test_from_existing_collection.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test if the Qdrant.from_existing_collection reuses the same collection.

## Detailed Analysis

### Functions

#### `test_qdrant_from_existing_collection_uses_same_collection(vector_name: str)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
