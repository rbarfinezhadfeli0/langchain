# File Documentation: libs/partners/qdrant/tests/integration_tests/test_embedding_interface.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/integration_tests/test_embedding_interface.py`
- **Filename**: `test_embedding_interface.py`
- **Extension**: `.py`
- **Size**: 1,733 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/tests/integration_tests/test_embedding_interface.py`.

## Original Source

```py
from __future__ import annotations

import uuid
from collections.abc import Callable
from typing import TYPE_CHECKING

import pytest  # type: ignore[import-not-found]

from langchain_qdrant import Qdrant
from tests.integration_tests.common import ConsistentFakeEmbeddings

if TYPE_CHECKING:
    from langchain_core.embeddings import Embeddings


@pytest.mark.parametrize(
    ("embeddings", "embedding_function"),
    [
        (ConsistentFakeEmbeddings(), None),
        (ConsistentFakeEmbeddings().embed_query, None),
        (None, ConsistentFakeEmbeddings().embed_query),
    ],
)
def test_qdrant_embedding_interface(
    embeddings: Embeddings | None, embedding_function: Callable | None
) -> None:
    """Test Qdrant may accept different types for embeddings."""
    from qdrant_client import QdrantClient

    client = QdrantClient(":memory:")
    collection_name = uuid.uuid4().hex

    Qdrant(
        client,
        collection_name,
        embeddings=embeddings,
        embedding_function=embedding_function,
    )


@pytest.mark.parametrize(
    ("embeddings", "embedding_function"),
    [
        (ConsistentFakeEmbeddings(), ConsistentFakeEmbeddings().embed_query),
        (None, None),
    ],
)
def test_qdrant_embedding_interface_raises_value_error(
    embeddings: Embeddings | None, embedding_function: Callable | None
) -> None:
    """Test Qdrant requires only one method for embeddings."""
    from qdrant_client import QdrantClient

    client = QdrantClient(":memory:")
    collection_name = uuid.uuid4().hex

    with pytest.raises(ValueError):
        Qdrant(
            client,
            collection_name,
            embeddings=embeddings,
            embedding_function=embedding_function,
        )

```

## High-Level Overview

**File**: `libs/partners/qdrant/tests/integration_tests/test_embedding_interface.py`

This file contains 64 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `uuid`
- `collections.abc import Callable`
- `typing import TYPE_CHECKING`
- `pytest  # type: ignore[import-not-found]`
- `langchain_qdrant import Qdrant`
- `tests.integration_tests.common import ConsistentFakeEmbeddings`

#### Functions

This file defines the following functions:

- `test_qdrant_embedding_interface(
    embeddings: Embeddings | None, embedding_function: Callable | None
)`
- `test_qdrant_embedding_interface_raises_value_error(
    embeddings: Embeddings | None, embedding_function: Callable | None
)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/qdrant/tests/integration_tests/test_embedding_interface.py](../../../../../libs/partners/qdrant/tests/integration_tests/test_embedding_interface.py)
- **Keyword Index**: [test_embedding_interface.py_kw.md](./test_embedding_interface.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

