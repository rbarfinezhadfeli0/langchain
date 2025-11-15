# File Documentation: libs/core/tests/unit_tests/indexing/test_in_memory_indexer.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/indexing/test_in_memory_indexer.py`
- **Filename**: `test_in_memory_indexer.py`
- **Extension**: `.py`
- **Size**: 1,699 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/indexing/test_in_memory_indexer.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/indexing/test_in_memory_indexer.py`

This file contains 54 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import AsyncGenerator, Generator`
- `pytest`
- `langchain_tests.integration_tests.indexer import (`
- `typing_extensions import override`
- `langchain_core.documents import Document`
- `langchain_core.indexing.base import DocumentIndex`
- `langchain_core.indexing.in_memory import (`

#### Classes

This file defines the following classes:

- `TestDocumentIndexerTestSuite`
- `TestAsyncDocumentIndexerTestSuite`

#### Functions

This file defines the following functions:

- `test_sync_retriever()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/indexing/test_in_memory_indexer.py](../../../../../libs/core/tests/unit_tests/indexing/test_in_memory_indexer.py)
- **Keyword Index**: [test_in_memory_indexer.py_kw.md](./test_in_memory_indexer.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

