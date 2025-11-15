# File Documentation: libs/standard-tests/tests/unit_tests/test_in_memory_base_store.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_in_memory_base_store.py`
- **Filename**: `test_in_memory_base_store.py`
- **Extension**: `.py`
- **Size**: 828 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/tests/unit_tests/test_in_memory_base_store.py`.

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

## High-Level Overview

**File**: `libs/standard-tests/tests/unit_tests/test_in_memory_base_store.py`

This file contains 35 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.stores import InMemoryStore`
- `typing_extensions import override`
- `langchain_tests.integration_tests.base_store import (`

#### Classes

This file defines the following classes:

- `TestInMemoryStore`
- `TestInMemoryStoreAsync`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/tests/unit_tests/test_in_memory_base_store.py](../../../../libs/standard-tests/tests/unit_tests/test_in_memory_base_store.py)
- **Keyword Index**: [test_in_memory_base_store.py_kw.md](./test_in_memory_base_store.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

