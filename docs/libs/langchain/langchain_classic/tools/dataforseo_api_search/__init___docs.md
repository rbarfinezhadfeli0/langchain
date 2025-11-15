# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/dataforseo_api_search/__init__.py`
- **Type**: .py
- **Size**: 936 bytes
- **Lines**: 35

## Original Source

```py
"""DataForSeo API Toolkit."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.dataforseo_api_search.tool import (
        DataForSeoAPISearchResults,
        DataForSeoAPISearchRun,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "DataForSeoAPISearchRun": "langchain_community.tools.dataforseo_api_search.tool",
    "DataForSeoAPISearchResults": (
        "langchain_community.tools.dataforseo_api_search.tool"
    ),
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "DataForSeoAPISearchResults",
    "DataForSeoAPISearchRun",
]

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

DataForSeo API Toolkit.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_tools_dataforseo_api_search___init___test.py`
