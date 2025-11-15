# Documentation: test_base.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/document_loaders/test_base.py`
- **Type**: .py
- **Size**: 945 bytes
- **Lines**: 31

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

## Overview

This is a Python source file: `test_base.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test Base Schema of documents.

## Detailed Analysis

### Functions

#### `test_base_blob_parser()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
