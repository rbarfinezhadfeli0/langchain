# File Documentation: libs/partners/anthropic/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 1,063 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/anthropic/tests/unit_tests/test_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests."""

import pytest
from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests import ChatModelUnitTests
from pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]

from langchain_anthropic import ChatAnthropic


class TestAnthropicStandard(ChatModelUnitTests):
    """Use the standard chat model unit tests against the `ChatAnthropic` class."""

    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatAnthropic

    @property
    def chat_model_params(self) -> dict:
        return {"model": "claude-3-haiku-20240307"}


@pytest.mark.benchmark
def test_init_time_with_client(benchmark: BenchmarkFixture) -> None:
    """Test initialization time, accounting for lazy loading of client."""

    def _init_in_loop_with_clients() -> None:
        for _ in range(10):
            llm = ChatAnthropic(model="claude-3-5-haiku-20241022")
            _ = llm._client
            _ = llm._async_client

    benchmark(_init_in_loop_with_clients)

```

## High-Level Overview

**File**: `libs/partners/anthropic/tests/unit_tests/test_standard.py`

This file contains 34 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.unit_tests import ChatModelUnitTests`
- `pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]`
- `langchain_anthropic import ChatAnthropic`

#### Classes

This file defines the following classes:

- `TestAnthropicStandard`

#### Functions

This file defines the following functions:

- `test_init_time_with_client(benchmark: BenchmarkFixture)`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/anthropic/tests/unit_tests/test_standard.py](../../../../../libs/partners/anthropic/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

