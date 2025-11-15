# File Documentation: libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_existing.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_existing.py`
- **Filename**: `test_from_existing.py`
- **Extension**: `.py`
- **Size**: 1,696 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_existing.py`.

## Original Source

```py
import uuid

import pytest

from langchain_qdrant.qdrant import QdrantVectorStore, RetrievalMode
from tests.integration_tests.common import (
    ConsistentFakeEmbeddings,
    ConsistentFakeSparseEmbeddings,
)
from tests.integration_tests.fixtures import qdrant_locations, retrieval_modes


@pytest.mark.parametrize("location", qdrant_locations(use_in_memory=False))
@pytest.mark.parametrize("vector_name", ["", "my-vector"])
@pytest.mark.parametrize("retrieval_mode", retrieval_modes())
@pytest.mark.parametrize(
    "sparse_vector_name", ["my-sparse-vector", "another-sparse-vector"]
)
def test_qdrant_from_existing_collection_uses_same_collection(
    location: str,
    vector_name: str,
    retrieval_mode: RetrievalMode,
    sparse_vector_name: str,
) -> None:
    """Test if the QdrantVectorStore.from_existing_collection reuses the collection."""
    collection_name = uuid.uuid4().hex
    docs = ["foo"]
    QdrantVectorStore.from_texts(
        docs,
        embedding=ConsistentFakeEmbeddings(),
        collection_name=collection_name,
        location=location,
        vector_name=vector_name,
        retrieval_mode=retrieval_mode,
        sparse_vector_name=sparse_vector_name,
        sparse_embedding=ConsistentFakeSparseEmbeddings(),
    )

    qdrant = QdrantVectorStore.from_existing_collection(
        collection_name,
        embedding=ConsistentFakeEmbeddings(),
        location=location,
        vector_name=vector_name,
        retrieval_mode=retrieval_mode,
        sparse_vector_name=sparse_vector_name,
        sparse_embedding=ConsistentFakeSparseEmbeddings(),
    )
    qdrant.add_texts(["baz", "bar"])

    assert qdrant.client.count(collection_name).count == 3

```

## High-Level Overview

**File**: `libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_existing.py`

This file contains 51 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `uuid`
- `pytest`
- `langchain_qdrant.qdrant import QdrantVectorStore, RetrievalMode`
- `tests.integration_tests.common import (`
- `tests.integration_tests.fixtures import qdrant_locations, retrieval_modes`

#### Functions

This file defines the following functions:

- `test_qdrant_from_existing_collection_uses_same_collection(
    location: str,
    vector_name: str,
    retrieval_mode: RetrievalMode,
    sparse_vector_name: str,
)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_existing.py](../../../../../../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_existing.py)
- **Keyword Index**: [test_from_existing.py_kw.md](./test_from_existing.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

