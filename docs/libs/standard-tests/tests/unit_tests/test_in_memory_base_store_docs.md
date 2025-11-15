# Documentation: test_in_memory_base_store.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_in_memory_base_store.py`
- **Type**: .py
- **Size**: 828 bytes
- **Lines**: 35

## Original Source

```py
"""Tests for the InMemoryStore class."""

import pytest
from langchain_core.stores import InMemoryStore
from typing_extensions import override

from langchain_tests.integration_tests.base_store import (
    BaseStoreAsyncTests,
    BaseStoreSyncTests,
)


class TestInMemoryStore(BaseStoreSyncTests[str]):
    @pytest.fixture
    @override
    def three_values(self) -> tuple[str, str, str]:
        return "foo", "bar", "buzz"

    @pytest.fixture
    @override
    def kv_store(self) -> InMemoryStore:
        return InMemoryStore()


class TestInMemoryStoreAsync(BaseStoreAsyncTests[str]):
    @pytest.fixture
    @override
    def three_values(self) -> tuple[str, str, str]:
        return "foo", "bar", "buzz"

    @pytest.fixture
    @override
    async def kv_store(self) -> InMemoryStore:
        return InMemoryStore()

```

## Overview

This is a Python source file: `test_in_memory_base_store.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Tests for the InMemoryStore class.

## Detailed Analysis

### Classes

#### `TestInMemoryStore`
- Inherits from: `BaseStoreSyncTests[str]`

#### `TestInMemoryStoreAsync`
- Inherits from: `BaseStoreAsyncTests[str]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
