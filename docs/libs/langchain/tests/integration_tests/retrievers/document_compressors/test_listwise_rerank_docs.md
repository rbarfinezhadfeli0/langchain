# Documentation: test_listwise_rerank.py

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/retrievers/document_compressors/test_listwise_rerank.py`
- **Type**: .py
- **Size**: 778 bytes
- **Lines**: 26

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

## Overview

This is a Python source file: `test_listwise_rerank.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_list_rerank()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
