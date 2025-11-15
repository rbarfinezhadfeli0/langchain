# File Documentation: libs/langchain/tests/unit_tests/document_transformers/test_imports.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/document_transformers/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 536 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/document_transformers/test_imports.py`.

## Original Source

```py
from langchain_classic import document_transformers

EXPECTED_ALL = [
    "BeautifulSoupTransformer",
    "DoctranQATransformer",
    "DoctranTextTranslator",
    "DoctranPropertyExtractor",
    "EmbeddingsClusteringFilter",
    "EmbeddingsRedundantFilter",
    "GoogleTranslateTransformer",
    "get_stateful_documents",
    "LongContextReorder",
    "NucliaTextTransformer",
    "OpenAIMetadataTagger",
    "Html2TextTransformer",
]


def test_all_imports() -> None:
    assert set(document_transformers.__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/document_transformers/test_imports.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic import document_transformers`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/document_transformers/test_imports.py](../../../../../libs/langchain/tests/unit_tests/document_transformers/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

