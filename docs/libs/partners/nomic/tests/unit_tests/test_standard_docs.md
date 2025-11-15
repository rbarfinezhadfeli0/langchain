# Documentation: test_standard.py

## File Metadata

- **Path**: `libs/partners/nomic/tests/unit_tests/test_standard.py`
- **Type**: .py
- **Size**: 507 bytes
- **Lines**: 18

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

## Overview

This is a Python source file: `test_standard.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Unit tests for standard tests in Nomic partner integration.

## Detailed Analysis

### Functions

#### `test_nomic_embeddings_init_time(benchmark: BenchmarkFixture)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
