# Documentation: extract_hyperlinks.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/playwright/extract_hyperlinks.py`
- **Type**: .py
- **Size**: 914 bytes
- **Lines**: 33

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import ExtractHyperlinksTool
    from langchain_community.tools.playwright.extract_hyperlinks import (
        ExtractHyperlinksToolInput,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "ExtractHyperlinksToolInput": (
        "langchain_community.tools.playwright.extract_hyperlinks"
    ),
    "ExtractHyperlinksTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "ExtractHyperlinksTool",
    "ExtractHyperlinksToolInput",
]

```

## Overview

This is a Python source file: `extract_hyperlinks.py`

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

Look for tests in `tests/` directories matching `test_extract_hyperlinks.py` or `libs_langchain_langchain_classic_tools_playwright_extract_hyperlinks_test.py`
