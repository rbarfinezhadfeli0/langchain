# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/tavily_search/__init__.py`
- **Type**: .py
- **Size**: 848 bytes
- **Lines**: 33

## Original Source

```py
"""Tavily Search API toolkit."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.tavily_search.tool import (
        TavilyAnswer,
        TavilySearchResults,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "TavilySearchResults": "langchain_community.tools.tavily_search.tool",
    "TavilyAnswer": "langchain_community.tools.tavily_search.tool",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "TavilyAnswer",
    "TavilySearchResults",
]

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Tavily Search API toolkit.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_tools_tavily_search___init___test.py`
