# Documentation: test_in_memory_cache.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_in_memory_cache.py`
- **Type**: .py
- **Size**: 519 bytes
- **Lines**: 23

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

## Overview

This is a Python source file: `test_in_memory_cache.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

## Detailed Analysis

### Classes

#### `TestInMemoryCache`
- Inherits from: `SyncCacheTestSuite`

#### `TestInMemoryCacheAsync`
- Inherits from: `AsyncCacheTestSuite`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
