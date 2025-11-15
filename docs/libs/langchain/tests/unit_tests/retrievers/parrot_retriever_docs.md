# Documentation: parrot_retriever.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/parrot_retriever.py`
- **Type**: .py
- **Size**: 541 bytes
- **Lines**: 19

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

## Overview

This is a Python source file: `parrot_retriever.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Test util that parrots the query back as documents.

## Detailed Analysis

### Classes

#### `FakeParrotRetriever`
- Inherits from: `BaseRetriever`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_parrot_retriever.py` or `libs_langchain_tests_unit_tests_retrievers_parrot_retriever_test.py`
