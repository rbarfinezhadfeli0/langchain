# File Documentation: libs/langchain/tests/unit_tests/document_loaders/test_base.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/document_loaders/test_base.py`
- **Filename**: `test_base.py`
- **Extension**: `.py`
- **Size**: 945 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/document_loaders/test_base.py`.

## Original Source

```py
"""Test Base Schema of documents."""

from collections.abc import Iterator

from langchain_core.document_loaders import BaseBlobParser, Blob
from langchain_core.documents import Document
from typing_extensions import override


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

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/document_loaders/test_base.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Iterator`
- `langchain_core.document_loaders import BaseBlobParser, Blob`
- `langchain_core.documents import Document`
- `typing_extensions import override`

#### Functions

This file defines the following functions:

- `test_base_blob_parser()`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/document_loaders/test_base.py](../../../../../libs/langchain/tests/unit_tests/document_loaders/test_base.py)
- **Keyword Index**: [test_base.py_kw.md](./test_base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

