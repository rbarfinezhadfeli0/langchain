# Documentation: conftest_store.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/conftest_store.py`
- **Type**: .py
- **Size**: 1131 bytes
- **Lines**: 59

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

## Overview

This is a Python source file: `conftest_store.py`

- Contains function definitions
- Imports external modules
- Uses asynchronous programming

## Detailed Analysis

### Functions

#### `_store_memory()`

#### `_store_memory_aio()`

#### `_store_postgres()`

#### `_store_postgres_pipe()`

#### `_store_postgres_pool()`

#### `_store_postgres_aio()`

#### `_store_postgres_aio_pipe()`

#### `_store_postgres_aio_pool()`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
