# File Documentation: libs/standard-tests/tests/unit_tests/test_in_memory_vectorstore.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_in_memory_vectorstore.py`
- **Filename**: `test_in_memory_vectorstore.py`
- **Extension**: `.py`
- **Size**: 1,198 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/tests/unit_tests/test_in_memory_vectorstore.py`.

## Original Source

```py
from __future__ import annotations

import pytest
from langchain_core.vectorstores import (
    InMemoryVectorStore,
    VectorStore,
)

from langchain_tests.integration_tests.vectorstores import VectorStoreIntegrationTests


class TestInMemoryVectorStore(VectorStoreIntegrationTests):
    @pytest.fixture
    def vectorstore(self) -> VectorStore:
        embeddings = self.get_embeddings()
        return InMemoryVectorStore(embedding=embeddings)


class WithoutGetByIdsVectorStore(InMemoryVectorStore):
    """InMemoryVectorStore that does not implement get_by_ids."""

    get_by_ids = VectorStore.get_by_ids


class TestWithoutGetByIdVectorStore(VectorStoreIntegrationTests):
    @pytest.fixture
    def vectorstore(self) -> VectorStore:
        embeddings = self.get_embeddings()
        return WithoutGetByIdsVectorStore(embedding=embeddings)

    @property
    def has_get_by_ids(self) -> bool:
        return False

    def test_get_by_ids_fails(self, vectorstore: VectorStore) -> None:
        with pytest.raises(
            NotImplementedError,
            match="WithoutGetByIdsVectorStore does not yet support get_by_ids",
        ):
            vectorstore.get_by_ids(["id1", "id2"])

```

## High-Level Overview

**File**: `libs/standard-tests/tests/unit_tests/test_in_memory_vectorstore.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `pytest`
- `langchain_core.vectorstores import (`
- `langchain_tests.integration_tests.vectorstores import VectorStoreIntegrationTests`

#### Classes

This file defines the following classes:

- `TestInMemoryVectorStore`
- `WithoutGetByIdsVectorStore`
- `TestWithoutGetByIdVectorStore`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/tests/unit_tests/test_in_memory_vectorstore.py](../../../../libs/standard-tests/tests/unit_tests/test_in_memory_vectorstore.py)
- **Keyword Index**: [test_in_memory_vectorstore.py_kw.md](./test_in_memory_vectorstore.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

