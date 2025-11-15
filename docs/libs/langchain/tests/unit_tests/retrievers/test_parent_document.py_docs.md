# File Documentation: libs/langchain/tests/unit_tests/retrievers/test_parent_document.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/test_parent_document.py`
- **Filename**: `test_parent_document.py`
- **Extension**: `.py`
- **Size**: 1,537 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/retrievers/test_parent_document.py`.

## Original Source

```py
from collections.abc import Sequence
from typing import Any

from langchain_core.documents import Document
from langchain_text_splitters.character import CharacterTextSplitter
from typing_extensions import override

from langchain_classic.retrievers import ParentDocumentRetriever
from langchain_classic.storage import InMemoryStore
from tests.unit_tests.indexes.test_indexing import InMemoryVectorStore


class InMemoryVectorstoreWithSearch(InMemoryVectorStore):
    @override
    def similarity_search(
        self,
        query: str,
        k: int = 4,
        **kwargs: Any,
    ) -> list[Document]:
        res = self.store.get(query)
        if res is None:
            return []
        return [res]

    @override
    def add_documents(self, documents: Sequence[Document], **kwargs: Any) -> list[str]:
        print(documents)  # noqa: T201
        return super().add_documents(
            documents,
            ids=[f"{i}" for i in range(len(documents))],
        )


def test_parent_document_retriever_initialization() -> None:
    vectorstore = InMemoryVectorstoreWithSearch()
    store = InMemoryStore()
    child_splitter = CharacterTextSplitter(chunk_size=400)
    documents = [Document(page_content="test document")]
    retriever = ParentDocumentRetriever(
        vectorstore=vectorstore,
        docstore=store,
        child_splitter=child_splitter,
    )
    retriever.add_documents(documents)
    results = retriever.invoke("0")
    assert len(results) > 0
    assert results[0].page_content == "test document"

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/retrievers/test_parent_document.py`

This file contains 49 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Sequence`
- `typing import Any`
- `langchain_core.documents import Document`
- `langchain_text_splitters.character import CharacterTextSplitter`
- `typing_extensions import override`
- `langchain_classic.retrievers import ParentDocumentRetriever`
- `langchain_classic.storage import InMemoryStore`
- `tests.unit_tests.indexes.test_indexing import InMemoryVectorStore`

#### Classes

This file defines the following classes:

- `InMemoryVectorstoreWithSearch`

#### Functions

This file defines the following functions:

- `test_parent_document_retriever_initialization()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/retrievers/test_parent_document.py](../../../../../libs/langchain/tests/unit_tests/retrievers/test_parent_document.py)
- **Keyword Index**: [test_parent_document.py_kw.md](./test_parent_document.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

