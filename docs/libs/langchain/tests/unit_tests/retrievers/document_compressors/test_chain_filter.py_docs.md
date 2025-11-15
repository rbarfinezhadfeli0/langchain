# File Documentation: libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_filter.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_filter.py`
- **Filename**: `test_chain_filter.py`
- **Extension**: `.py`
- **Size**: 1,565 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_filter.py`.

## Original Source

```py
from langchain_core.documents import Document
from langchain_core.language_models import FakeListChatModel

from langchain_classic.retrievers.document_compressors import LLMChainFilter


def test_llm_chain_filter() -> None:
    documents = [
        Document(
            page_content="Candlepin bowling is popular in New England.",
            metadata={"a": 1},
        ),
        Document(
            page_content="Candlepin bowling balls are smaller.",
            metadata={"b": 2},
        ),
        Document(page_content="The moon is round.", metadata={"c": 3}),
    ]
    llm = FakeListChatModel(responses=["YES", "YES", "NO"])
    doc_compressor = LLMChainFilter.from_llm(llm)
    output = doc_compressor.compress_documents(
        documents,
        "Tell me about Candlepin bowling.",
    )
    expected = documents[:2]
    assert output == expected


async def test_llm_chain_extractor_async() -> None:
    documents = [
        Document(
            page_content="Candlepin bowling is popular in New England.",
            metadata={"a": 1},
        ),
        Document(
            page_content="Candlepin bowling balls are smaller.",
            metadata={"b": 2},
        ),
        Document(page_content="The moon is round.", metadata={"c": 3}),
    ]
    llm = FakeListChatModel(responses=["YES", "YES", "NO"])
    doc_compressor = LLMChainFilter.from_llm(llm)
    output = await doc_compressor.acompress_documents(
        documents,
        "Tell me about Candlepin bowling.",
    )
    expected = documents[:2]
    assert output == expected

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_filter.py`

This file contains 49 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`
- `langchain_core.language_models import FakeListChatModel`
- `langchain_classic.retrievers.document_compressors import LLMChainFilter`

#### Functions

This file defines the following functions:

- `test_llm_chain_filter()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_filter.py](../../../../../../libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_filter.py)
- **Keyword Index**: [test_chain_filter.py_kw.md](./test_chain_filter.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

