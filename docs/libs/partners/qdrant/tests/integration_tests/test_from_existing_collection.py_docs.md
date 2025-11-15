# File Documentation: libs/partners/qdrant/tests/integration_tests/test_from_existing_collection.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/test_from_existing_collection.py`
- **Filename**: `test_from_existing_collection.py`
- **Extension**: `.py`
- **Size**: 1,203 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/tests/integration_tests/test_from_existing_collection.py`.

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

## High-Level Overview

**File**: `libs/partners/qdrant/tests/integration_tests/test_from_existing_collection.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `tempfile`
- `uuid`
- `pytest  # type: ignore[import-not-found]`
- `langchain_qdrant import Qdrant`
- `tests.integration_tests.common import ConsistentFakeEmbeddings`

#### Functions

This file defines the following functions:

- `test_qdrant_from_existing_collection_uses_same_collection(vector_name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/qdrant/tests/integration_tests/test_from_existing_collection.py](../../../../../libs/partners/qdrant/tests/integration_tests/test_from_existing_collection.py)
- **Keyword Index**: [test_from_existing_collection.py_kw.md](./test_from_existing_collection.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

