# File Documentation: libs/partners/qdrant/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/qdrant/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 1,051 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/tests/unit_tests/test_standard.py`.

## Original Source

```py
import pytest
from langchain_core.embeddings import Embeddings
from pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]

from langchain_qdrant import QdrantVectorStore


class MockEmbeddings(Embeddings):
    """Mock embeddings for testing."""

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Mock embed_documents method."""
        return [[1.0, 2.0, 3.0] for _ in texts]

    def embed_query(self) -> list[float]:  # type: ignore[override]
        """Mock embed_query method."""
        return [1.0, 2.0, 3.0]


@pytest.mark.benchmark
def test_qdrant_vectorstore_init_time(benchmark: BenchmarkFixture) -> None:
    """Test QdrantVectorStore initialization time."""

    def _init_qdrant_vectorstore() -> None:
        for _ in range(10):
            QdrantVectorStore.from_texts(
                texts=["test"],
                embedding=MockEmbeddings(),
                location=":memory:",
                collection_name="test",
            )

    benchmark(_init_qdrant_vectorstore)

```

## High-Level Overview

**File**: `libs/partners/qdrant/tests/unit_tests/test_standard.py`

This file contains 34 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.embeddings import Embeddings`
- `pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]`
- `langchain_qdrant import QdrantVectorStore`

#### Classes

This file defines the following classes:

- `MockEmbeddings`

#### Functions

This file defines the following functions:

- `test_qdrant_vectorstore_init_time(benchmark: BenchmarkFixture)`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/qdrant/tests/unit_tests/test_standard.py](../../../../../libs/partners/qdrant/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

