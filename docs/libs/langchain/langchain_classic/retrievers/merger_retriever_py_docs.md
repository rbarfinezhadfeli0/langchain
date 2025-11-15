# Documentation: libs/langchain/langchain_classic/retrievers/merger_retriever.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/retrievers/merger_retriever.py`
- **Type**: .py
- **Size**: 3628 bytes (3.54 KB)
- **Lines**: 120
- **Last Modified**: 1763196664.0

---

## Original Source

```py
import asyncio

from langchain_core.callbacks import (
    AsyncCallbackManagerForRetrieverRun,
    CallbackManagerForRetrieverRun,
)
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever


class MergerRetriever(BaseRetriever):
    """Retriever that merges the results of multiple retrievers."""

    retrievers: list[BaseRetriever]
    """A list of retrievers to merge."""

    def _get_relevant_documents(
        self,
        query: str,
        *,
        run_manager: CallbackManagerForRetrieverRun,
    ) -> list[Document]:
        """Get the relevant documents for a given query.

        Args:
            query: The query to search for.
            run_manager: The callback handler to use.

        Returns:
            A list of relevant documents.
        """
        # Merge the results of the retrievers.
        return self.merge_documents(query, run_manager)

    async def _aget_relevant_documents(
        self,
        query: str,
        *,
        run_manager: AsyncCallbackManagerForRetrieverRun,
    ) -> list[Document]:
        """Asynchronously get the relevant documents for a given query.

        Args:
            query: The query to search for.
            run_manager: The callback handler to use.

        Returns:
            A list of relevant documents.
        """
        # Merge the results of the retrievers.
        return await self.amerge_documents(query, run_manager)

    def merge_documents(
        self,
        query: str,
        run_manager: CallbackManagerForRetrieverRun,
    ) -> list[Document]:
        """Merge the results of the retrievers.

        Args:
            query: The query to search for.
            run_manager: The callback handler to use.

        Returns:
            A list of merged documents.
        """
        # Get the results of all retrievers.
        retriever_docs = [
            retriever.invoke(
                query,
                config={"callbacks": run_manager.get_child(f"retriever_{i + 1}")},
            )
            for i, retriever in enumerate(self.retrievers)
        ]

        # Merge the results of the retrievers.
        merged_documents = []
        max_docs = max(map(len, retriever_docs), default=0)
        for i in range(max_docs):
            for _retriever, doc in zip(self.retrievers, retriever_docs, strict=False):
                if i < len(doc):
                    merged_documents.append(doc[i])

        return merged_documents

    async def amerge_documents(
        self,
        query: str,
        run_manager: AsyncCallbackManagerForRetrieverRun,
    ) -> list[Document]:
        """Asynchronously merge the results of the retrievers.

        Args:
            query: The query to search for.
            run_manager: The callback handler to use.

        Returns:
            A list of merged documents.
        """
        # Get the results of all retrievers.
        retriever_docs = await asyncio.gather(
            *(
                retriever.ainvoke(
                    query,
                    config={"callbacks": run_manager.get_child(f"retriever_{i + 1}")},
                )
                for i, retriever in enumerate(self.retrievers)
            ),
        )

        # Merge the results of the retrievers.
        merged_documents = []
        max_docs = max(map(len, retriever_docs), default=0)
        for i in range(max_docs):
            for _retriever, doc in zip(self.retrievers, retriever_docs, strict=False):
                if i < len(doc):
                    merged_documents.append(doc[i])

        return merged_documents

```

---

## High-Level Overview

**Module Description:**
Retriever that merges the results of multiple retrievers.

**Summary:**
- **Imports**: 5 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Classes

#### `MergerRetriever` (line 11)

Retriever that merges the results of multiple retrievers.

**Methods**: `_get_relevant_documents`, `merge_documents`

### Functions

#### `_get_relevant_documents(self, query)` (line 17)

Get the relevant documents for a given query.

Args:
    query: The query to search for.
    run_manager: The callback handler to use.

Returns:
    A list of relevant documents.

#### `merge_documents(self, query, run_manager)` (line 53)

Merge the results of the retrievers.

Args:
    query: The query to search for.
    run_manager: The callback handler to use.

Returns:
    A list of merged documents.

### Dependencies

**Imported modules:**
- `asyncio`
- `langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun`
- `langchain_core.callbacks.CallbackManagerForRetrieverRun`
- `langchain_core.documents.Document`
- `langchain_core.retrievers.BaseRetriever`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/retrievers/merger_retriever_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
