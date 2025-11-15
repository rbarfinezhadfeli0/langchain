# File Documentation: libs/langchain/tests/unit_tests/document_loaders/parsers/test_public_api.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/document_loaders/parsers/test_public_api.py`
- **Filename**: `test_public_api.py`
- **Extension**: `.py`
- **Size**: 464 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/document_loaders/parsers/test_public_api.py`.

## Original Source

```py
from langchain_classic.document_loaders.parsers import __all__


def test_parsers_public_api_correct() -> None:
    """Test public API of parsers for breaking changes."""
    assert set(__all__) == {
        "BS4HTMLParser",
        "DocAIParser",
        "GrobidParser",
        "LanguageParser",
        "OpenAIWhisperParser",
        "PyPDFParser",
        "PDFMinerParser",
        "PyMuPDFParser",
        "PyPDFium2Parser",
        "PDFPlumberParser",
    }

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/document_loaders/parsers/test_public_api.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.document_loaders.parsers import __all__`

#### Functions

This file defines the following functions:

- `test_parsers_public_api_correct()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/document_loaders/parsers/test_public_api.py](../../../../../../libs/langchain/tests/unit_tests/document_loaders/parsers/test_public_api.py)
- **Keyword Index**: [test_public_api.py_kw.md](./test_public_api.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

