# File Documentation: libs/langchain/tests/unit_tests/retrievers/sequential_retriever.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/sequential_retriever.py`
- **Filename**: `sequential_retriever.py`
- **Extension**: `.py`
- **Size**: 844 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/retrievers/sequential_retriever.py`.

## Original Source

```py
from typing import Any

from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever
from typing_extensions import override


class SequentialRetriever(BaseRetriever):
    """Test util that returns a sequence of documents."""

    sequential_responses: list[list[Document]]
    response_index: int = 0

    @override
    def _get_relevant_documents(
        self,
        query: str,
        **kwargs: Any,
    ) -> list[Document]:
        if self.response_index >= len(self.sequential_responses):
            return []
        self.response_index += 1
        return self.sequential_responses[self.response_index - 1]

    @override
    async def _aget_relevant_documents(
        self,
        query: str,
        **kwargs: Any,
    ) -> list[Document]:
        return self._get_relevant_documents(query)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/retrievers/sequential_retriever.py`

This file contains 32 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.documents import Document`
- `langchain_core.retrievers import BaseRetriever`
- `typing_extensions import override`

#### Classes

This file defines the following classes:

- `SequentialRetriever`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/retrievers/sequential_retriever.py](../../../../../libs/langchain/tests/unit_tests/retrievers/sequential_retriever.py)
- **Keyword Index**: [sequential_retriever.py_kw.md](./sequential_retriever.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

