# Documentation: conftest_checkpointer.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/conftest_checkpointer.py`
- **Type**: .py
- **Size**: 1419 bytes
- **Lines**: 65

## Original Source

```py
from contextlib import asynccontextmanager, contextmanager

from .memory_assert import (
    MemorySaverAssertImmutable,
)


@contextmanager
def _checkpointer_memory():
    yield MemorySaverAssertImmutable()


@asynccontextmanager
async def _checkpointer_memory_aio():
    yield MemorySaverAssertImmutable()


# Placeholder functions for other checkpointer types that aren't available
@contextmanager
def _checkpointer_sqlite():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()


@contextmanager
def _checkpointer_postgres():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()


@contextmanager
def _checkpointer_postgres_pipe():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()


@contextmanager
def _checkpointer_postgres_pool():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()


@asynccontextmanager
async def _checkpointer_sqlite_aio():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()


@asynccontextmanager
async def _checkpointer_postgres_aio():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()


@asynccontextmanager
async def _checkpointer_postgres_aio_pipe():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()


@asynccontextmanager
async def _checkpointer_postgres_aio_pool():
    # Fallback to memory for now
    yield MemorySaverAssertImmutable()

```

## Overview

This is a Python source file: `conftest_checkpointer.py`

- Contains function definitions
- Imports external modules
- Uses asynchronous programming

## Detailed Analysis

### Functions

#### `_checkpointer_memory()`

#### `_checkpointer_memory_aio()`

#### `_checkpointer_sqlite()`

#### `_checkpointer_postgres()`

#### `_checkpointer_postgres_pipe()`

#### `_checkpointer_postgres_pool()`

#### `_checkpointer_sqlite_aio()`

#### `_checkpointer_postgres_aio()`

#### `_checkpointer_postgres_aio_pipe()`

#### `_checkpointer_postgres_aio_pool()`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
