# Documentation: test_standard.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/unit_tests/test_standard.py`
- **Type**: .py
- **Size**: 1063 bytes
- **Lines**: 34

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

## Overview

This is a Python source file: `test_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Standard LangChain interface tests.

## Detailed Analysis

### Classes

#### `TestAnthropicStandard`
- Inherits from: `ChatModelUnitTests`

### Functions

#### `test_init_time_with_client(benchmark: BenchmarkFixture)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
