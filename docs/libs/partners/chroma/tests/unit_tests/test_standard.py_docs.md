# File Documentation: libs/partners/chroma/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/chroma/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 938 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/chroma/tests/unit_tests/test_standard.py`.

## Original Source

```py
from collections.abc import Generator

import pytest
from langchain_core.vectorstores import VectorStore
from langchain_tests.integration_tests.vectorstores import VectorStoreIntegrationTests
from pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]

from langchain_chroma import Chroma


class TestChromaStandard(VectorStoreIntegrationTests):
    @pytest.fixture
    def vectorstore(self) -> Generator[VectorStore, None, None]:  # type: ignore[override]
        """Get an empty vectorstore for unit tests."""
        store = Chroma(embedding_function=self.get_embeddings())
        try:
            yield store
        finally:
            store.delete_collection()


@pytest.mark.benchmark
def test_chroma_init_time(benchmark: BenchmarkFixture) -> None:
    """Test Chroma initialization time."""

    def _init_chroma() -> None:
        for _ in range(10):
            Chroma()

    benchmark(_init_chroma)

```

## High-Level Overview

**File**: `libs/partners/chroma/tests/unit_tests/test_standard.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Generator`
- `pytest`
- `langchain_core.vectorstores import VectorStore`
- `langchain_tests.integration_tests.vectorstores import VectorStoreIntegrationTests`
- `pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]`
- `langchain_chroma import Chroma`

#### Classes

This file defines the following classes:

- `TestChromaStandard`

#### Functions

This file defines the following functions:

- `test_chroma_init_time(benchmark: BenchmarkFixture)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/chroma/tests/unit_tests/test_standard.py](../../../../../libs/partners/chroma/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

