# File Documentation: libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_extract.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_extract.py`
- **Filename**: `test_chain_extract.py`
- **Extension**: `.py`
- **Size**: 2,663 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_extract.py`.

## Original Source

```py
from langchain_core.documents import Document
from langchain_core.language_models import FakeListChatModel

from langchain_classic.retrievers.document_compressors import LLMChainExtractor


def test_llm_chain_extractor() -> None:
    documents = [
        Document(
            page_content=(
                "The sky is blue. Candlepin bowling is popular in New England."
            ),
            metadata={"a": 1},
        ),
        Document(
            page_content=(
                "Mercury is the closest planet to the Sun. "
                "Candlepin bowling balls are smaller."
            ),
            metadata={"b": 2},
        ),
        Document(page_content="The moon is round.", metadata={"c": 3}),
    ]
    llm = FakeListChatModel(
        responses=[
            "Candlepin bowling is popular in New England.",
            "Candlepin bowling balls are smaller.",
            "NO_OUTPUT",
        ],
    )
    doc_compressor = LLMChainExtractor.from_llm(llm)
    output = doc_compressor.compress_documents(
        documents,
        "Tell me about Candlepin bowling.",
    )
    expected = documents = [
        Document(
            page_content="Candlepin bowling is popular in New England.",
            metadata={"a": 1},
        ),
        Document(
            page_content="Candlepin bowling balls are smaller.",
            metadata={"b": 2},
        ),
    ]
    assert output == expected


async def test_llm_chain_extractor_async() -> None:
    documents = [
        Document(
            page_content=(
                "The sky is blue. Candlepin bowling is popular in New England."
            ),
            metadata={"a": 1},
        ),
        Document(
            page_content=(
                "Mercury is the closest planet to the Sun. "
                "Candlepin bowling balls are smaller."
            ),
            metadata={"b": 2},
        ),
        Document(page_content="The moon is round.", metadata={"c": 3}),
    ]
    llm = FakeListChatModel(
        responses=[
            "Candlepin bowling is popular in New England.",
            "Candlepin bowling balls are smaller.",
            "NO_OUTPUT",
        ],
    )
    doc_compressor = LLMChainExtractor.from_llm(llm)
    output = await doc_compressor.acompress_documents(
        documents,
        "Tell me about Candlepin bowling.",
    )
    expected = [
        Document(
            page_content="Candlepin bowling is popular in New England.",
            metadata={"a": 1},
        ),
        Document(
            page_content="Candlepin bowling balls are smaller.",
            metadata={"b": 2},
        ),
    ]
    assert output == expected

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_extract.py`

This file contains 89 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`
- `langchain_core.language_models import FakeListChatModel`
- `langchain_classic.retrievers.document_compressors import LLMChainExtractor`

#### Functions

This file defines the following functions:

- `test_llm_chain_extractor()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_extract.py](../../../../../../libs/langchain/tests/unit_tests/retrievers/document_compressors/test_chain_extract.py)
- **Keyword Index**: [test_chain_extract.py_kw.md](./test_chain_extract.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

