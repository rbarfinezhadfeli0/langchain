# File Documentation: libs/langchain_v1/tests/unit_tests/agents/conftest_checkpointer.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/conftest_checkpointer.py`
- **Filename**: `conftest_checkpointer.py`
- **Extension**: `.py`
- **Size**: 1,419 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/conftest_checkpointer.py`.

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

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/conftest_checkpointer.py`

This file contains 65 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `contextlib import asynccontextmanager, contextmanager`
- `.memory_assert import (`

#### Functions

This file defines the following functions:

- `_checkpointer_memory()`
- `_checkpointer_sqlite()`
- `_checkpointer_postgres()`
- `_checkpointer_postgres_pipe()`
- `_checkpointer_postgres_pool()`

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/conftest_checkpointer.py](../../../../../libs/langchain_v1/tests/unit_tests/agents/conftest_checkpointer.py)
- **Keyword Index**: [conftest_checkpointer.py_kw.md](./conftest_checkpointer.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

