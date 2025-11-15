# Documentation: test_standard.py

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/test_standard.py`
- **Type**: .py
- **Size**: 450 bytes
- **Lines**: 16

## Original Source

```py
import pytest
from pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import]

from langchain_prompty import create_chat_prompt


@pytest.mark.benchmark
def test_create_chat_prompt_init_time(benchmark: BenchmarkFixture) -> None:
    """Test create_chat_prompt initialization time."""

    def _create_chat_prompts() -> None:
        for _ in range(10):
            create_chat_prompt("Hello world")

    benchmark(_create_chat_prompts)

```

## Overview

This is a Python source file: `test_standard.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test create_chat_prompt initialization time.

## Detailed Analysis

### Functions

#### `test_create_chat_prompt_init_time(benchmark: BenchmarkFixture)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
