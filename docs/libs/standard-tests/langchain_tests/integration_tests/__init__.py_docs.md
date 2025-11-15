# File Documentation: libs/standard-tests/langchain_tests/integration_tests/__init__.py

## File Metadata

- **Path**: `libs/standard-tests/langchain_tests/integration_tests/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,186 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/langchain_tests/integration_tests/__init__.py`.

## Original Source

```py
"""Integration tests for LangChain components."""

# ruff: noqa: E402
import pytest

# Rewrite assert statements for test suite so that implementations can
# see the full error message from failed asserts.
# https://docs.pytest.org/en/7.1.x/how-to/writing_plugins.html#assertion-rewriting
modules = [
    "base_store",
    "cache",
    "chat_models",
    "vectorstores",
    "embeddings",
    "tools",
    "retrievers",
]

for module in modules:
    pytest.register_assert_rewrite(f"langchain_tests.integration_tests.{module}")

from .base_store import BaseStoreAsyncTests, BaseStoreSyncTests
from .cache import AsyncCacheTestSuite, SyncCacheTestSuite
from .chat_models import ChatModelIntegrationTests
from .embeddings import EmbeddingsIntegrationTests
from .retrievers import RetrieversIntegrationTests
from .tools import ToolsIntegrationTests
from .vectorstores import VectorStoreIntegrationTests

__all__ = [
    "AsyncCacheTestSuite",
    "BaseStoreAsyncTests",
    "BaseStoreSyncTests",
    "ChatModelIntegrationTests",
    "EmbeddingsIntegrationTests",
    "RetrieversIntegrationTests",
    "SyncCacheTestSuite",
    "ToolsIntegrationTests",
    "VectorStoreIntegrationTests",
]

```

## High-Level Overview

**File**: `libs/standard-tests/langchain_tests/integration_tests/__init__.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `.base_store import BaseStoreAsyncTests, BaseStoreSyncTests`
- `.cache import AsyncCacheTestSuite, SyncCacheTestSuite`
- `.chat_models import ChatModelIntegrationTests`
- `.embeddings import EmbeddingsIntegrationTests`
- `.retrievers import RetrieversIntegrationTests`
- `.tools import ToolsIntegrationTests`
- `.vectorstores import VectorStoreIntegrationTests`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/langchain_tests/integration_tests/__init__.py](../../../../libs/standard-tests/langchain_tests/integration_tests/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

