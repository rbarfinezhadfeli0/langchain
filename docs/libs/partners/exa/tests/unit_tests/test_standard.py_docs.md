# File Documentation: libs/partners/exa/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/exa/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 485 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/exa/tests/unit_tests/test_standard.py`.

## Original Source

```py
"""Standard unit tests for ExaSearchRetriever."""

import pytest
from pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]

from langchain_exa import ExaSearchRetriever


@pytest.mark.benchmark
def test_exa_retriever_init_time(benchmark: BenchmarkFixture) -> None:
    """Test ExaSearchRetriever initialization time."""

    def _init_exa_retriever() -> None:
        for _ in range(10):
            ExaSearchRetriever()

    benchmark(_init_exa_retriever)

```

## High-Level Overview

**File**: `libs/partners/exa/tests/unit_tests/test_standard.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]`
- `langchain_exa import ExaSearchRetriever`

#### Functions

This file defines the following functions:

- `test_exa_retriever_init_time(benchmark: BenchmarkFixture)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/exa/tests/unit_tests/test_standard.py](../../../../../libs/partners/exa/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

