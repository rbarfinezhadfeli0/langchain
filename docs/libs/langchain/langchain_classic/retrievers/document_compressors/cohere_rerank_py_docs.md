# Documentation: libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py`
- **Type**: .py
- **Size**: 4416 bytes (4.31 KB)
- **Lines**: 125
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

from collections.abc import Sequence
from copy import deepcopy
from typing import Any

from langchain_core._api.deprecation import deprecated
from langchain_core.callbacks import Callbacks
from langchain_core.documents import BaseDocumentCompressor, Document
from langchain_core.utils import get_from_dict_or_env
from pydantic import ConfigDict, model_validator
from typing_extensions import override


@deprecated(
    since="0.0.30",
    removal="1.0",
    alternative_import="langchain_cohere.CohereRerank",
)
class CohereRerank(BaseDocumentCompressor):
    """Document compressor that uses `Cohere Rerank API`."""

    client: Any = None
    """Cohere client to use for compressing documents."""
    top_n: int | None = 3
    """Number of documents to return."""
    model: str = "rerank-english-v2.0"
    """Model to use for reranking."""
    cohere_api_key: str | None = None
    """Cohere API key. Must be specified directly or via environment variable
        COHERE_API_KEY."""
    user_agent: str = "langchain"
    """Identifier for the application making the request."""

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        extra="forbid",
    )

    @model_validator(mode="before")
    @classmethod
    def validate_environment(cls, values: dict) -> Any:
        """Validate that api key and python package exists in environment."""
        if not values.get("client"):
            try:
                import cohere
            except ImportError as e:
                msg = (
                    "Could not import cohere python package. "
                    "Please install it with `pip install cohere`."
                )
                raise ImportError(msg) from e
            cohere_api_key = get_from_dict_or_env(
                values,
                "cohere_api_key",
                "COHERE_API_KEY",
            )
            client_name = values.get("user_agent", "langchain")
            values["client"] = cohere.Client(cohere_api_key, client_name=client_name)
        return values

    def rerank(
        self,
        documents: Sequence[str | Document | dict],
        query: str,
        *,
        model: str | None = None,
        top_n: int | None = -1,
        max_chunks_per_doc: int | None = None,
    ) -> list[dict[str, Any]]:
        """Returns an ordered list of documents ordered by their relevance to the provided query.

        Args:
            query: The query to use for reranking.
            documents: A sequence of documents to rerank.
            model: The model to use for re-ranking. Default to self.model.
            top_n : The number of results to return. If `None` returns all results.
            max_chunks_per_doc : The maximum number of chunks derived from a document.
        """  # noqa: E501
        if len(documents) == 0:  # to avoid empty api call
            return []
        docs = [
            doc.page_content if isinstance(doc, Document) else doc for doc in documents
        ]
        model = model or self.model
        top_n = top_n if (top_n is None or top_n > 0) else self.top_n
        results = self.client.rerank(
            query=query,
            documents=docs,
            model=model,
            top_n=top_n,
            max_chunks_per_doc=max_chunks_per_doc,
        )
        if hasattr(results, "results"):
            results = results.results
        return [
            {"index": res.index, "relevance_score": res.relevance_score}
            for res in results
        ]

    @override
    def compress_documents(
        self,
        documents: Sequence[Document],
        query: str,
        callbacks: Callbacks | None = None,
    ) -> Sequence[Document]:
        """Compress documents using Cohere's rerank API.

        Args:
            documents: A sequence of documents to compress.
            query: The query to use for compressing the documents.
            callbacks: Callbacks to run during the compression process.

        Returns:
            A sequence of compressed documents.
        """
        compressed = []
        for res in self.rerank(documents, query):
            doc = documents[res["index"]]
            doc_copy = Document(doc.page_content, metadata=deepcopy(doc.metadata))
            doc_copy.metadata["relevance_score"] = res["relevance_score"]
            compressed.append(doc_copy)
        return compressed

```

---

## High-Level Overview

**Module Description:**
Document compressor that uses `Cohere Rerank API`.

**Summary:**
- **Imports**: 13 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Classes

#### `CohereRerank` (line 20)

Document compressor that uses `Cohere Rerank API`.

**Methods**: `validate_environment`, `rerank`, `compress_documents`

### Functions

#### `validate_environment(cls, values)` (line 42)

Validate that api key and python package exists in environment.

#### `rerank(self, documents, query)` (line 62)

Returns an ordered list of documents ordered by their relevance to the provided query.

Args:
    query: The query to use for reranking.
    documents: A sequence of documents to rerank.
    model: The model to use for re-ranking. Default to self.model.
    top_n : The number of results to return. If `None` returns all results.
    max_chunks_per_doc : The maximum number of chunks derived from a document.

#### `compress_documents(self, documents, query, callbacks)` (line 102)

Compress documents using Cohere's rerank API.

Args:
    documents: A sequence of documents to compress.
    query: The query to use for compressing the documents.
    callbacks: Callbacks to run during the compression process.

Returns:
    A sequence of compressed documents.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `cohere`
- `collections.abc.Sequence`
- `copy.deepcopy`
- `langchain_core._api.deprecation.deprecated`
- `langchain_core.callbacks.Callbacks`
- `langchain_core.documents.BaseDocumentCompressor`
- `langchain_core.documents.Document`
- `langchain_core.utils.get_from_dict_or_env`
- `pydantic.ConfigDict`
- `pydantic.model_validator`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
