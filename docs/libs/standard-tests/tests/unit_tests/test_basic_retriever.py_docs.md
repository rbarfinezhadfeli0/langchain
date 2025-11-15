# File Documentation: libs/standard-tests/tests/unit_tests/test_basic_retriever.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_basic_retriever.py`
- **Filename**: `test_basic_retriever.py`
- **Extension**: `.py`
- **Size**: 840 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/tests/unit_tests/test_basic_retriever.py`.

## Original Source

```py
from typing import Any

from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever

from langchain_tests.integration_tests import RetrieversIntegrationTests


class ParrotRetriever(BaseRetriever):
    parrot_name: str
    k: int = 3

    def _get_relevant_documents(self, query: str, **kwargs: Any) -> list[Document]:
        k = kwargs.get("k", self.k)
        return [Document(page_content=f"{self.parrot_name} says: {query}")] * k


class TestParrotRetrieverIntegration(RetrieversIntegrationTests):
    @property
    def retriever_constructor(self) -> type[ParrotRetriever]:
        return ParrotRetriever

    @property
    def retriever_constructor_params(self) -> dict:
        return {"parrot_name": "Polly"}

    @property
    def retriever_query_example(self) -> str:
        return "parrot"

```

## High-Level Overview

**File**: `libs/standard-tests/tests/unit_tests/test_basic_retriever.py`

This file contains 30 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.documents import Document`
- `langchain_core.retrievers import BaseRetriever`
- `langchain_tests.integration_tests import RetrieversIntegrationTests`

#### Classes

This file defines the following classes:

- `ParrotRetriever`
- `TestParrotRetrieverIntegration`

## Related Files

- **Source**: [libs/standard-tests/tests/unit_tests/test_basic_retriever.py](../../../../libs/standard-tests/tests/unit_tests/test_basic_retriever.py)
- **Keyword Index**: [test_basic_retriever.py_kw.md](./test_basic_retriever.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

