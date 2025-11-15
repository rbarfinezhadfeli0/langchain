# File Documentation: libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py`
- **Filename**: `cross_encoder_rerank.py`
- **Extension**: `.py`
- **Size**: 1,613 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py`.

## Original Source

```py
from __future__ import annotations

import operator
from collections.abc import Sequence

from langchain_core.callbacks import Callbacks
from langchain_core.documents import BaseDocumentCompressor, Document
from pydantic import ConfigDict
from typing_extensions import override

from langchain_classic.retrievers.document_compressors.cross_encoder import (
    BaseCrossEncoder,
)


class CrossEncoderReranker(BaseDocumentCompressor):
    """Document compressor that uses CrossEncoder for reranking."""

    model: BaseCrossEncoder
    """CrossEncoder model to use for scoring similarity
      between the query and documents."""
    top_n: int = 3
    """Number of documents to return."""

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        extra="forbid",
    )

    @override
    def compress_documents(
        self,
        documents: Sequence[Document],
        query: str,
        callbacks: Callbacks | None = None,
    ) -> Sequence[Document]:
        """Rerank documents using CrossEncoder.

        Args:
            documents: A sequence of documents to compress.
            query: The query to use for compressing the documents.
            callbacks: Callbacks to run during the compression process.

        Returns:
            A sequence of compressed documents.
        """
        scores = self.model.score([(query, doc.page_content) for doc in documents])
        docs_with_scores = list(zip(documents, scores, strict=False))
        result = sorted(docs_with_scores, key=operator.itemgetter(1), reverse=True)
        return [doc for doc, _ in result[: self.top_n]]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py`

This file contains 51 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `operator`
- `collections.abc import Sequence`
- `langchain_core.callbacks import Callbacks`
- `langchain_core.documents import BaseDocumentCompressor, Document`
- `pydantic import ConfigDict`
- `typing_extensions import override`
- `langchain_classic.retrievers.document_compressors.cross_encoder import (`

#### Classes

This file defines the following classes:

- `CrossEncoderReranker`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py](../../../../../libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py)
- **Keyword Index**: [cross_encoder_rerank.py_kw.md](./cross_encoder_rerank.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

