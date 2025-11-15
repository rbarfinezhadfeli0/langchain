# Documentation: test_standard.py

## File Metadata

- **Path**: `libs/partners/chroma/tests/unit_tests/test_standard.py`
- **Type**: .py
- **Size**: 938 bytes
- **Lines**: 31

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

## Overview

This is a Python source file: `test_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Get an empty vectorstore for unit tests.

## Detailed Analysis

### Classes

#### `TestChromaStandard`
- Inherits from: `VectorStoreIntegrationTests`

### Functions

#### `test_chroma_init_time(benchmark: BenchmarkFixture)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
