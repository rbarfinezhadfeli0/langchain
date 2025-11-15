# File Documentation: libs/partners/chroma/tests/unit_tests/test_vectorstores.py

## File Metadata

- **Path**: `libs/partners/chroma/tests/unit_tests/test_vectorstores.py`
- **Filename**: `test_vectorstores.py`
- **Extension**: `.py`
- **Size**: 851 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/chroma/tests/unit_tests/test_vectorstores.py`.

## Original Source

```py
from langchain_core.embeddings.fake import (
    FakeEmbeddings,
)

from langchain_chroma.vectorstores import Chroma


def test_initialization() -> None:
    """Test integration vectorstore initialization."""
    texts = ["foo", "bar", "baz"]
    Chroma.from_texts(
        collection_name="test_collection",
        texts=texts,
        embedding=FakeEmbeddings(size=10),
    )


def test_similarity_search() -> None:
    """Test similarity search by Chroma."""
    texts = ["foo", "bar", "baz"]
    metadatas = [{"page": str(i)} for i in range(len(texts))]
    docsearch = Chroma.from_texts(
        collection_name="test_collection",
        texts=texts,
        embedding=FakeEmbeddings(size=10),
        metadatas=metadatas,
    )
    output = docsearch.similarity_search("foo", k=1)
    docsearch.delete_collection()
    assert len(output) == 1

```

## High-Level Overview

**File**: `libs/partners/chroma/tests/unit_tests/test_vectorstores.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.embeddings.fake import (`
- `langchain_chroma.vectorstores import Chroma`

#### Functions

This file defines the following functions:

- `test_initialization()`
- `test_similarity_search()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/chroma/tests/unit_tests/test_vectorstores.py](../../../../../libs/partners/chroma/tests/unit_tests/test_vectorstores.py)
- **Keyword Index**: [test_vectorstores.py_kw.md](./test_vectorstores.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

