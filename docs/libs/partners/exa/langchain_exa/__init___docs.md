# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/exa/langchain_exa/__init__.py`
- **Type**: .py
- **Size**: 404 bytes
- **Lines**: 18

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

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

LangChain integration for Exa.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_exa_langchain_exa___init___test.py`
