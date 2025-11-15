# File Documentation: libs/langchain/tests/unit_tests/retrievers/test_multi_query.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/test_multi_query.py`
- **Filename**: `test_multi_query.py`
- **Extension**: `.py`
- **Size**: 1,775 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/retrievers/test_multi_query.py`.

## Original Source

```py
import pytest
from langchain_core.documents import Document

from langchain_classic.retrievers.multi_query import (
    LineListOutputParser,
    _unique_documents,
)


@pytest.mark.parametrize(
    ("documents", "expected"),
    [
        ([], []),
        ([Document(page_content="foo")], [Document(page_content="foo")]),
        ([Document(page_content="foo")] * 2, [Document(page_content="foo")]),
        (
            [Document(page_content="foo", metadata={"bar": "baz"})] * 2,
            [Document(page_content="foo", metadata={"bar": "baz"})],
        ),
        (
            [Document(page_content="foo", metadata={"bar": [1, 2]})] * 2,
            [Document(page_content="foo", metadata={"bar": [1, 2]})],
        ),
        (
            [Document(page_content="foo", metadata={"bar": {1, 2}})] * 2,
            [Document(page_content="foo", metadata={"bar": {1, 2}})],
        ),
        (
            [
                Document(page_content="foo", metadata={"bar": [1, 2]}),
                Document(page_content="foo", metadata={"bar": [2, 1]}),
            ],
            [
                Document(page_content="foo", metadata={"bar": [1, 2]}),
                Document(page_content="foo", metadata={"bar": [2, 1]}),
            ],
        ),
    ],
)
def test__unique_documents(documents: list[Document], expected: list[Document]) -> None:
    assert _unique_documents(documents) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("foo\nbar\nbaz", ["foo", "bar", "baz"]),
        ("foo\nbar\nbaz\n", ["foo", "bar", "baz"]),
        ("foo\n\nbar", ["foo", "bar"]),
    ],
)
def test_line_list_output_parser(text: str, expected: list[str]) -> None:
    parser = LineListOutputParser()
    assert parser.parse(text) == expected

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/retrievers/test_multi_query.py`

This file contains 55 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.documents import Document`
- `langchain_classic.retrievers.multi_query import (`

#### Functions

This file defines the following functions:

- `test__unique_documents(documents: list[Document], expected: list[Document])`
- `test_line_list_output_parser(text: str, expected: list[str])`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/retrievers/test_multi_query.py](../../../../../libs/langchain/tests/unit_tests/retrievers/test_multi_query.py)
- **Keyword Index**: [test_multi_query.py_kw.md](./test_multi_query.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

