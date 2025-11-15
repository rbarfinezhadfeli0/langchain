# Documentation: url_playwright.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/url_playwright.py`
- **Type**: .py
- **Size**: 1041 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_loaders import PlaywrightURLLoader
    from langchain_community.document_loaders.url_playwright import (
        PlaywrightEvaluator,
        UnstructuredHtmlEvaluator,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "PlaywrightEvaluator": "langchain_community.document_loaders.url_playwright",
    "UnstructuredHtmlEvaluator": "langchain_community.document_loaders.url_playwright",
    "PlaywrightURLLoader": "langchain_community.document_loaders",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "PlaywrightEvaluator",
    "PlaywrightURLLoader",
    "UnstructuredHtmlEvaluator",
]

```

## Overview

This is a Python source file: `url_playwright.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Look up attributes dynamically.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_url_playwright.py` or `libs_langchain_langchain_classic_document_loaders_url_playwright_test.py`
