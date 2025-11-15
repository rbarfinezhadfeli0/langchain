# File Documentation: libs/langchain/langchain_classic/retrievers/document_compressors/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,335 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/retrievers/document_compressors/__init__.py`.

## Original Source

```py
import importlib
from typing import Any

from langchain_classic.retrievers.document_compressors.base import (
    DocumentCompressorPipeline,
)
from langchain_classic.retrievers.document_compressors.chain_extract import (
    LLMChainExtractor,
)
from langchain_classic.retrievers.document_compressors.chain_filter import (
    LLMChainFilter,
)
from langchain_classic.retrievers.document_compressors.cohere_rerank import CohereRerank
from langchain_classic.retrievers.document_compressors.cross_encoder_rerank import (
    CrossEncoderReranker,
)
from langchain_classic.retrievers.document_compressors.embeddings_filter import (
    EmbeddingsFilter,
)
from langchain_classic.retrievers.document_compressors.listwise_rerank import (
    LLMListwiseRerank,
)

_module_lookup = {
    "FlashrankRerank": "langchain_community.document_compressors.flashrank_rerank",
}


def __getattr__(name: str) -> Any:
    if name in _module_lookup:
        module = importlib.import_module(_module_lookup[name])
        return getattr(module, name)
    msg = f"module {__name__} has no attribute {name}"
    raise AttributeError(msg)


__all__ = [
    "CohereRerank",
    "CrossEncoderReranker",
    "DocumentCompressorPipeline",
    "EmbeddingsFilter",
    "FlashrankRerank",
    "LLMChainExtractor",
    "LLMChainFilter",
    "LLMListwiseRerank",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/retrievers/document_compressors/__init__.py`

This file contains 47 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib`
- `typing import Any`
- `langchain_classic.retrievers.document_compressors.base import (`
- `langchain_classic.retrievers.document_compressors.chain_extract import (`
- `langchain_classic.retrievers.document_compressors.chain_filter import (`
- `langchain_classic.retrievers.document_compressors.cohere_rerank import CohereRerank`
- `langchain_classic.retrievers.document_compressors.cross_encoder_rerank import (`
- `langchain_classic.retrievers.document_compressors.embeddings_filter import (`
- `langchain_classic.retrievers.document_compressors.listwise_rerank import (`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

## Related Files

- **Source**: [libs/langchain/langchain_classic/retrievers/document_compressors/__init__.py](../../../../../libs/langchain/langchain_classic/retrievers/document_compressors/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

