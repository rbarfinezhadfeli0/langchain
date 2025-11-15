# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/google_serper/__init__.py`
- **Type**: .py
- **Size**: 823 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import GoogleSerperResults, GoogleSerperRun

"""Google Serper API Toolkit."""
"""Tool for the Serer.dev Google Search API."""

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "GoogleSerperRun": "langchain_community.tools",
    "GoogleSerperResults": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "GoogleSerperResults",
    "GoogleSerperRun",
]

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Google Serper API Toolkit.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_tools_google_serper___init___test.py`
