# File Documentation: libs/partners/prompty/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 450 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/prompty/tests/unit_tests/test_standard.py`.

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

## High-Level Overview

**File**: `libs/partners/prompty/tests/unit_tests/test_standard.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import]`
- `langchain_prompty import create_chat_prompt`

#### Functions

This file defines the following functions:

- `test_create_chat_prompt_init_time(benchmark: BenchmarkFixture)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/prompty/tests/unit_tests/test_standard.py](../../../../../libs/partners/prompty/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

