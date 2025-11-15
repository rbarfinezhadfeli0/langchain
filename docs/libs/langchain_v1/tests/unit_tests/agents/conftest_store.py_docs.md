# File Documentation: libs/langchain_v1/tests/unit_tests/agents/conftest_store.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/conftest_store.py`
- **Filename**: `conftest_store.py`
- **Extension**: `.py`
- **Size**: 1,131 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/conftest_store.py`.

## Original Source

```py
from contextlib import asynccontextmanager, contextmanager

from langgraph.store.memory import InMemoryStore


@contextmanager
def _store_memory():
    store = InMemoryStore()
    yield store


@asynccontextmanager
async def _store_memory_aio():
    store = InMemoryStore()
    yield store


# Placeholder functions for other store types that aren't available
@contextmanager
def _store_postgres():
    # Fallback to memory for now
    store = InMemoryStore()
    yield store


@contextmanager
def _store_postgres_pipe():
    # Fallback to memory for now
    store = InMemoryStore()
    yield store


@contextmanager
def _store_postgres_pool():
    # Fallback to memory for now
    store = InMemoryStore()
    yield store


@asynccontextmanager
async def _store_postgres_aio():
    # Fallback to memory for now
    store = InMemoryStore()
    yield store


@asynccontextmanager
async def _store_postgres_aio_pipe():
    # Fallback to memory for now
    store = InMemoryStore()
    yield store


@asynccontextmanager
async def _store_postgres_aio_pool():
    # Fallback to memory for now
    store = InMemoryStore()
    yield store

```

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/conftest_store.py`

This file contains 59 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `contextlib import asynccontextmanager, contextmanager`
- `langgraph.store.memory import InMemoryStore`

#### Functions

This file defines the following functions:

- `_store_memory()`
- `_store_postgres()`
- `_store_postgres_pipe()`
- `_store_postgres_pool()`

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/conftest_store.py](../../../../../libs/langchain_v1/tests/unit_tests/agents/conftest_store.py)
- **Keyword Index**: [conftest_store.py_kw.md](./conftest_store.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

