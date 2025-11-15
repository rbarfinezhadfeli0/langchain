# Documentation: test_basic_retriever.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_basic_retriever.py`
- **Type**: .py
- **Size**: 840 bytes
- **Lines**: 30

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

## Overview

This is a Python source file: `test_basic_retriever.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

## Detailed Analysis

### Classes

#### `ParrotRetriever`
- Inherits from: `BaseRetriever`

#### `TestParrotRetrieverIntegration`
- Inherits from: `RetrieversIntegrationTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
