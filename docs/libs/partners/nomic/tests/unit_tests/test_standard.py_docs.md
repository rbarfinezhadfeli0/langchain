# File Documentation: libs/partners/nomic/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/nomic/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 507 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/nomic/tests/unit_tests/test_standard.py`.

## Original Source

```py
"""Unit tests for standard tests in Nomic partner integration."""

import pytest
from pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import]

from langchain_nomic import NomicEmbeddings


@pytest.mark.benchmark
def test_nomic_embeddings_init_time(benchmark: BenchmarkFixture) -> None:
    """Test NomicEmbeddings initialization time."""

    def _init_nomic_embeddings() -> None:
        for _ in range(10):
            NomicEmbeddings(model="test")

    benchmark(_init_nomic_embeddings)

```

## High-Level Overview

**File**: `libs/partners/nomic/tests/unit_tests/test_standard.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import]`
- `langchain_nomic import NomicEmbeddings`

#### Functions

This file defines the following functions:

- `test_nomic_embeddings_init_time(benchmark: BenchmarkFixture)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/nomic/tests/unit_tests/test_standard.py](../../../../../libs/partners/nomic/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

