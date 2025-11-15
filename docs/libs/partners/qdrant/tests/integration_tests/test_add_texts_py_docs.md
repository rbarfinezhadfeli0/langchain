# Documentation: libs/partners/qdrant/tests/integration_tests/test_add_texts.py

## File Metadata
- **Path**: `libs/partners/qdrant/tests/integration_tests/test_add_texts.py`
- **Type**: .py
- **Size**: 4762 bytes (4.65 KB)
- **Lines**: 139
- **Last Modified**: 1763196665.0

---

## Original Source

```py
from __future__ import annotations

import uuid

import pytest  # type: ignore[import-not-found]
from langchain_core.documents import Document

from langchain_qdrant import Qdrant
from tests.integration_tests.common import (
    ConsistentFakeEmbeddings,
    assert_documents_equals,
)


@pytest.mark.parametrize("batch_size", [1, 64])
@pytest.mark.parametrize("vector_name", [None, "my-vector"])
def test_qdrant_add_documents_extends_existing_collection(
    batch_size: int, vector_name: str | None
) -> None:
    """Test end to end construction and search."""
    texts = ["foo", "bar", "baz"]
    docsearch: Qdrant = Qdrant.from_texts(
        texts,
        ConsistentFakeEmbeddings(),
        location=":memory:",
        batch_size=batch_size,
        vector_name=vector_name,
    )

    new_texts = ["foobar", "foobaz"]
    docsearch.add_documents(
        [Document(page_content=content) for content in new_texts], batch_size=batch_size
    )
    output = docsearch.similarity_search("foobar", k=1)
    # ConsistentFakeEmbeddings return the same query embedding as the first document
    # embedding computed in `embedding.embed_documents`. Thus, "foo" embedding is the
    # same as "foobar" embedding
    assert_documents_equals(output, [Document(page_content="foobar")])


@pytest.mark.parametrize("batch_size", [1, 64])
def test_qdrant_add_texts_returns_all_ids(batch_size: int) -> None:
    """Test end to end Qdrant.add_texts returns unique ids."""
    docsearch: Qdrant = Qdrant.from_texts(
        ["foobar"],
        ConsistentFakeEmbeddings(),
        location=":memory:",
        batch_size=batch_size,
    )

    ids = docsearch.add_texts(["foo", "bar", "baz"])
    assert len(ids) == 3
    assert len(set(ids)) == 3


@pytest.mark.parametrize("vector_name", [None, "my-vector"])
def test_qdrant_add_texts_stores_duplicated_texts(vector_name: str | None) -> None:
    """Test end to end Qdrant.add_texts stores duplicated texts separately."""
    from qdrant_client import QdrantClient
    from qdrant_client.http import models as rest

    client = QdrantClient(":memory:")
    collection_name = uuid.uuid4().hex
    vectors_config = rest.VectorParams(size=10, distance=rest.Distance.COSINE)
    if vector_name is not None:
        vectors_config = {vector_name: vectors_config}  # type: ignore[assignment]
    client.recreate_collection(collection_name, vectors_config=vectors_config)

    vec_store = Qdrant(
        client,
        collection_name,
        embeddings=ConsistentFakeEmbeddings(),
        vector_name=vector_name,
    )
    ids = vec_store.add_texts(["abc", "abc"], [{"a": 1}, {"a": 2}])

    assert len(set(ids)) == 2
    assert client.count(collection_name).count == 2


@pytest.mark.parametrize("batch_size", [1, 64])
def test_qdrant_add_texts_stores_ids(batch_size: int) -> None:
    """Test end to end Qdrant.add_texts stores provided ids."""
    from qdrant_client import QdrantClient
    from qdrant_client.http import models as rest

    ids = [
        "fa38d572-4c31-4579-aedc-1960d79df6df",
        "cdc1aa36-d6ab-4fb2-8a94-56674fd27484",
    ]

    client = QdrantClient(":memory:")
    collection_name = uuid.uuid4().hex
    client.recreate_collection(
        collection_name,
        vectors_config=rest.VectorParams(size=10, distance=rest.Distance.COSINE),
    )

    vec_store = Qdrant(client, collection_name, ConsistentFakeEmbeddings())
    returned_ids = vec_store.add_texts(["abc", "def"], ids=ids, batch_size=batch_size)

    assert all(
        first == second for first, second in zip(ids, returned_ids, strict=False)
    )
    assert client.count(collection_name).count == 2
    stored_ids = [point.id for point in client.scroll(collection_name)[0]]
    assert set(ids) == set(stored_ids)


@pytest.mark.parametrize("vector_name", ["custom-vector"])
def test_qdrant_add_texts_stores_embeddings_as_named_vectors(vector_name: str) -> None:
    """Test end to end Qdrant.add_texts stores named vectors if name is provided."""
    from qdrant_client import QdrantClient
    from qdrant_client.http import models as rest

    collection_name = uuid.uuid4().hex

    client = QdrantClient(":memory:")
    client.recreate_collection(
        collection_name,
        vectors_config={
            vector_name: rest.VectorParams(size=10, distance=rest.Distance.COSINE)
        },
    )

    vec_store = Qdrant(
        client,
        collection_name,
        ConsistentFakeEmbeddings(),
        vector_name=vector_name,
    )
    vec_store.add_texts(["lorem", "ipsum", "dolor", "sit", "amet"])

    assert client.count(collection_name).count == 5
    assert all(
        vector_name in point.vector  # type: ignore[operator]
        for point in client.scroll(collection_name, with_vectors=True)[0]
    )

```

---

## High-Level Overview

**Module Description:**
Test end to end construction and search.

**Summary:**
- **Imports**: 13 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_qdrant_add_documents_extends_existing_collection(batch_size, vector_name)` (line 17)

Test end to end construction and search.

#### `test_qdrant_add_texts_returns_all_ids(batch_size)` (line 42)

Test end to end Qdrant.add_texts returns unique ids.

#### `test_qdrant_add_texts_stores_duplicated_texts(vector_name)` (line 57)

Test end to end Qdrant.add_texts stores duplicated texts separately.

#### `test_qdrant_add_texts_stores_ids(batch_size)` (line 82)

Test end to end Qdrant.add_texts stores provided ids.

#### `test_qdrant_add_texts_stores_embeddings_as_named_vectors(vector_name)` (line 111)

Test end to end Qdrant.add_texts stores named vectors if name is provided.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_core.documents.Document`
- `langchain_qdrant.Qdrant`
- `pytest`
- `qdrant_client.QdrantClient`
- `qdrant_client.http.models`
- `tests.integration_tests.common.ConsistentFakeEmbeddings`
- `tests.integration_tests.common.assert_documents_equals`
- `uuid`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/partners/qdrant/tests/integration_tests/test_add_texts.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
