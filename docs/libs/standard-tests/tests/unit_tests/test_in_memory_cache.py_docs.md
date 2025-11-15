# File Documentation: libs/standard-tests/tests/unit_tests/test_in_memory_cache.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_in_memory_cache.py`
- **Filename**: `test_in_memory_cache.py`
- **Extension**: `.py`
- **Size**: 519 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/tests/unit_tests/test_in_memory_cache.py`.

## Original Source

```py
import pytest
from langchain_core.caches import InMemoryCache
from typing_extensions import override

from langchain_tests.integration_tests.cache import (
    AsyncCacheTestSuite,
    SyncCacheTestSuite,
)


class TestInMemoryCache(SyncCacheTestSuite):
    @pytest.fixture
    @override
    def cache(self) -> InMemoryCache:
        return InMemoryCache()


class TestInMemoryCacheAsync(AsyncCacheTestSuite):
    @pytest.fixture
    @override
    async def cache(self) -> InMemoryCache:
        return InMemoryCache()

```

## High-Level Overview

**File**: `libs/standard-tests/tests/unit_tests/test_in_memory_cache.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.caches import InMemoryCache`
- `typing_extensions import override`
- `langchain_tests.integration_tests.cache import (`

#### Classes

This file defines the following classes:

- `TestInMemoryCache`
- `TestInMemoryCacheAsync`

## Related Files

- **Source**: [libs/standard-tests/tests/unit_tests/test_in_memory_cache.py](../../../../libs/standard-tests/tests/unit_tests/test_in_memory_cache.py)
- **Keyword Index**: [test_in_memory_cache.py_kw.md](./test_in_memory_cache.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

