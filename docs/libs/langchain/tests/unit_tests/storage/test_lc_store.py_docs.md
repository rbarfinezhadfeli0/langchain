# File Documentation: libs/langchain/tests/unit_tests/storage/test_lc_store.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/storage/test_lc_store.py`
- **Filename**: `test_lc_store.py`
- **Extension**: `.py`
- **Size**: 1,481 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/storage/test_lc_store.py`.

## Original Source

```py
import tempfile
from collections.abc import Generator
from typing import cast

import pytest
from langchain_core.documents import Document

from langchain_classic.storage._lc_store import create_kv_docstore, create_lc_store
from langchain_classic.storage.file_system import LocalFileStore


@pytest.fixture
def file_store() -> Generator[LocalFileStore, None, None]:
    # Create a temporary directory for testing
    with tempfile.TemporaryDirectory() as temp_dir:
        # Instantiate the LocalFileStore with the temporary directory as the root path
        store = LocalFileStore(temp_dir)
        yield store


def test_create_lc_store(file_store: LocalFileStore) -> None:
    """Test that a docstore is created from a base store."""
    docstore = create_lc_store(file_store)
    docstore.mset([("key1", Document(page_content="hello", metadata={"key": "value"}))])
    fetched_doc = cast("Document", docstore.mget(["key1"])[0])
    assert fetched_doc.page_content == "hello"
    assert fetched_doc.metadata == {"key": "value"}


def test_create_kv_store(file_store: LocalFileStore) -> None:
    """Test that a docstore is created from a base store."""
    docstore = create_kv_docstore(file_store)
    docstore.mset([("key1", Document(page_content="hello", metadata={"key": "value"}))])
    fetched_doc = docstore.mget(["key1"])[0]
    assert isinstance(fetched_doc, Document)
    assert fetched_doc.page_content == "hello"
    assert fetched_doc.metadata == {"key": "value"}

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/storage/test_lc_store.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `tempfile`
- `collections.abc import Generator`
- `typing import cast`
- `pytest`
- `langchain_core.documents import Document`
- `langchain_classic.storage._lc_store import create_kv_docstore, create_lc_store`
- `langchain_classic.storage.file_system import LocalFileStore`

#### Functions

This file defines the following functions:

- `file_store()`
- `test_create_lc_store(file_store: LocalFileStore)`
- `test_create_kv_store(file_store: LocalFileStore)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/storage/test_lc_store.py](../../../../../libs/langchain/tests/unit_tests/storage/test_lc_store.py)
- **Keyword Index**: [test_lc_store.py_kw.md](./test_lc_store.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

