# File Documentation: libs/langchain/tests/integration_tests/retrievers/document_compressors/test_listwise_rerank.py

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/retrievers/document_compressors/test_listwise_rerank.py`
- **Filename**: `test_listwise_rerank.py`
- **Extension**: `.py`
- **Size**: 778 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/integration_tests/retrievers/document_compressors/test_listwise_rerank.py`.

## Original Source

```py
from langchain_core.documents import Document

from langchain_classic.retrievers.document_compressors.listwise_rerank import (
    LLMListwiseRerank,
)


def test_list_rerank() -> None:
    from langchain_openai import ChatOpenAI

    documents = [
        Document("Sally is my friend from school"),
        Document("Steve is my friend from home"),
        Document("I didn't always like yogurt"),
        Document("I wonder why it's called football"),
        Document("Where's waldo"),
    ]

    reranker = LLMListwiseRerank.from_llm(
        llm=ChatOpenAI(model="gpt-3.5-turbo"),
        top_n=3,
    )
    compressed_docs = reranker.compress_documents(documents, "Who is steve")
    assert len(compressed_docs) == 3
    assert "Steve" in compressed_docs[0].page_content

```

## High-Level Overview

**File**: `libs/langchain/tests/integration_tests/retrievers/document_compressors/test_listwise_rerank.py`

This file contains 26 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`
- `langchain_classic.retrievers.document_compressors.listwise_rerank import (`

#### Functions

This file defines the following functions:

- `test_list_rerank()`

## Related Files

- **Source**: [libs/langchain/tests/integration_tests/retrievers/document_compressors/test_listwise_rerank.py](../../../../../../libs/langchain/tests/integration_tests/retrievers/document_compressors/test_listwise_rerank.py)
- **Keyword Index**: [test_listwise_rerank.py_kw.md](./test_listwise_rerank.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

