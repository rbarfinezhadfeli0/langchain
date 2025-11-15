# Documentation: test_in_memory_indexer.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/indexing/test_in_memory_indexer.py`
- **Type**: .py
- **Size**: 1699 bytes
- **Lines**: 54

## Original Source

```py
"""Test in memory indexer."""

from collections.abc import AsyncGenerator, Generator

import pytest
from langchain_tests.integration_tests.indexer import (
    AsyncDocumentIndexTestSuite,
    DocumentIndexerTestSuite,
)
from typing_extensions import override

from langchain_core.documents import Document
from langchain_core.indexing.base import DocumentIndex
from langchain_core.indexing.in_memory import (
    InMemoryDocumentIndex,
)


class TestDocumentIndexerTestSuite(DocumentIndexerTestSuite):
    @pytest.fixture
    @override
    def index(self) -> Generator[DocumentIndex, None, None]:
        yield InMemoryDocumentIndex()  # noqa: PT022


class TestAsyncDocumentIndexerTestSuite(AsyncDocumentIndexTestSuite):
    # Something funky is going on with mypy and async pytest fixture
    @pytest.fixture
    @override
    async def index(self) -> AsyncGenerator[DocumentIndex, None]:
        yield InMemoryDocumentIndex()  # noqa: PT022


def test_sync_retriever() -> None:
    index = InMemoryDocumentIndex()
    documents = [
        Document(id="1", page_content="hello world"),
        Document(id="2", page_content="goodbye cat"),
    ]
    index.upsert(documents)
    assert index.invoke("hello") == [documents[0], documents[1]]
    assert index.invoke("cat") == [documents[1], documents[0]]


async def test_async_retriever() -> None:
    index = InMemoryDocumentIndex()
    documents = [
        Document(id="1", page_content="hello world"),
        Document(id="2", page_content="goodbye cat"),
    ]
    await index.aupsert(documents)
    assert (await index.ainvoke("hello")) == [documents[0], documents[1]]
    assert (await index.ainvoke("cat")) == [documents[1], documents[0]]

```

## Overview

This is a Python source file: `test_in_memory_indexer.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Test in memory indexer.

## Detailed Analysis

### Classes

#### `TestDocumentIndexerTestSuite`
- Inherits from: `DocumentIndexerTestSuite`

#### `TestAsyncDocumentIndexerTestSuite`
- Inherits from: `AsyncDocumentIndexTestSuite`

### Functions

#### `test_sync_retriever()`
- Returns: `None`

#### `test_async_retriever()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
