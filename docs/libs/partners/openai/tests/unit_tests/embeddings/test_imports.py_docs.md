# File Documentation: libs/partners/openai/tests/unit_tests/embeddings/test_imports.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/embeddings/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 195 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/embeddings/test_imports.py`.

## Original Source

```py
from langchain_openai.embeddings import __all__

EXPECTED_ALL = ["OpenAIEmbeddings", "AzureOpenAIEmbeddings"]


def test_all_imports() -> None:
    assert sorted(EXPECTED_ALL) == sorted(__all__)

```

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/embeddings/test_imports.py`

This file contains 8 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_openai.embeddings import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/embeddings/test_imports.py](../../../../../../libs/partners/openai/tests/unit_tests/embeddings/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

