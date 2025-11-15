# Documentation: test_standard.py

## File Metadata

- **Path**: `libs/partners/exa/tests/unit_tests/test_standard.py`
- **Type**: .py
- **Size**: 485 bytes
- **Lines**: 18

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

## Overview

This is a Python source file: `test_standard.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Standard unit tests for ExaSearchRetriever.

## Detailed Analysis

### Functions

#### `test_exa_retriever_init_time(benchmark: BenchmarkFixture)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
