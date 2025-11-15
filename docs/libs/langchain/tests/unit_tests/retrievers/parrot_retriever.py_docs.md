# File Documentation: libs/langchain/tests/unit_tests/retrievers/parrot_retriever.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/parrot_retriever.py`
- **Filename**: `parrot_retriever.py`
- **Extension**: `.py`
- **Size**: 541 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/retrievers/parrot_retriever.py`.

## Original Source

```py
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever


class FakeParrotRetriever(BaseRetriever):
    """Test util that parrots the query back as documents."""

    def _get_relevant_documents(  # type: ignore[override]
        self,
        query: str,
    ) -> list[Document]:
        return [Document(page_content=query)]

    async def _aget_relevant_documents(  # type: ignore[override]
        self,
        query: str,
    ) -> list[Document]:
        return [Document(page_content=query)]

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/retrievers/parrot_retriever.py`

This file contains 19 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`
- `langchain_core.retrievers import BaseRetriever`

#### Classes

This file defines the following classes:

- `FakeParrotRetriever`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/retrievers/parrot_retriever.py](../../../../../libs/langchain/tests/unit_tests/retrievers/parrot_retriever.py)
- **Keyword Index**: [parrot_retriever.py_kw.md](./parrot_retriever.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

