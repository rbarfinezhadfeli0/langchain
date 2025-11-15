# Documentation: sequential_retriever.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/sequential_retriever.py`
- **Type**: .py
- **Size**: 844 bytes
- **Lines**: 32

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

## Overview

This is a Python source file: `sequential_retriever.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Test util that returns a sequence of documents.

## Detailed Analysis

### Classes

#### `SequentialRetriever`
- Inherits from: `BaseRetriever`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_sequential_retriever.py` or `libs_langchain_tests_unit_tests_retrievers_sequential_retriever_test.py`
