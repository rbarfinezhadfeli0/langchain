# File Documentation: libs/core/tests/unit_tests/document_loaders/test_base.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/document_loaders/test_base.py`
- **Filename**: `test_base.py`
- **Extension**: `.py`
- **Size**: 2,126 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/document_loaders/test_base.py`.

## Original Source

```py
"""Test Base Schema of documents."""

from collections.abc import Iterator

import pytest
from typing_extensions import override

from langchain_core.document_loaders.base import BaseBlobParser, BaseLoader
from langchain_core.documents import Document
from langchain_core.documents.base import Blob


def test_base_blob_parser() -> None:
    """Verify that the eager method is hooked up to the lazy method by default."""

    class MyParser(BaseBlobParser):
        """A simple parser that returns a single document."""

        @override
        def lazy_parse(self, blob: Blob) -> Iterator[Document]:
            """Lazy parsing interface."""
            yield Document(
                page_content="foo",
            )

    parser = MyParser()

    assert isinstance(parser.lazy_parse(Blob(data="who?")), Iterator)

    # We're verifying that the eager method is hooked up to the lazy method by default.
    docs = parser.parse(Blob(data="who?"))
    assert len(docs) == 1
    assert docs[0].page_content == "foo"


def test_default_lazy_load() -> None:
    class FakeLoader(BaseLoader):
        @override
        def load(self) -> list[Document]:
            return [
                Document(page_content="foo"),
                Document(page_content="bar"),
            ]

    loader = FakeLoader()
    docs = list(loader.lazy_load())
    assert docs == [Document(page_content="foo"), Document(page_content="bar")]


def test_lazy_load_not_implemented() -> None:
    class FakeLoader(BaseLoader):
        pass

    loader = FakeLoader()
    with pytest.raises(NotImplementedError):
        loader.lazy_load()


async def test_default_aload() -> None:
    class FakeLoader(BaseLoader):
        @override
        def lazy_load(self) -> Iterator[Document]:
            yield from [
                Document(page_content="foo"),
                Document(page_content="bar"),
            ]

    loader = FakeLoader()
    docs = loader.load()
    assert docs == [Document(page_content="foo"), Document(page_content="bar")]
    assert docs == [doc async for doc in loader.alazy_load()]
    assert docs == await loader.aload()

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/document_loaders/test_base.py`

This file contains 73 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Iterator`
- `pytest`
- `typing_extensions import override`
- `langchain_core.document_loaders.base import BaseBlobParser, BaseLoader`
- `langchain_core.documents import Document`
- `langchain_core.documents.base import Blob`

#### Functions

This file defines the following functions:

- `test_base_blob_parser()`
- `test_default_lazy_load()`
- `test_lazy_load_not_implemented()`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/document_loaders/test_base.py](../../../../../libs/core/tests/unit_tests/document_loaders/test_base.py)
- **Keyword Index**: [test_base.py_kw.md](./test_base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

