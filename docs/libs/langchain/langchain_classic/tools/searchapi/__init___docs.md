# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/searchapi/__init__.py`
- **Type**: .py
- **Size**: 805 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import SearchAPIResults, SearchAPIRun

"""SearchApi.io API Toolkit."""
"""Tool for the SearchApi.io Google SERP API."""

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "SearchAPIResults": "langchain_community.tools",
    "SearchAPIRun": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "SearchAPIResults",
    "SearchAPIRun",
]

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

SearchApi.io API Toolkit.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_tools_searchapi___init___test.py`
