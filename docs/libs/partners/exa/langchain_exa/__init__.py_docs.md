# File Documentation: libs/partners/exa/langchain_exa/__init__.py

## File Metadata

- **Path**: `libs/partners/exa/langchain_exa/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 404 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/exa/langchain_exa/__init__.py`.

## Original Source

```py
"""LangChain integration for Exa."""

from exa_py.api import (
    HighlightsContentsOptions,
    TextContentsOptions,
)

from langchain_exa.retrievers import ExaSearchRetriever
from langchain_exa.tools import ExaFindSimilarResults, ExaSearchResults

__all__ = [
    "ExaFindSimilarResults",
    "ExaSearchResults",
    "ExaSearchRetriever",
    "HighlightsContentsOptions",
    "TextContentsOptions",
]

```

## High-Level Overview

**File**: `libs/partners/exa/langchain_exa/__init__.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `exa_py.api import (`
- `langchain_exa.retrievers import ExaSearchRetriever`
- `langchain_exa.tools import ExaFindSimilarResults, ExaSearchResults`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/exa/langchain_exa/__init__.py](../../../../libs/partners/exa/langchain_exa/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

