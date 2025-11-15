# Documentation: tavily_search_api.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/tavily_search_api.py`
- **Type**: .py
- **Size**: 841 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.retrievers import TavilySearchAPIRetriever
    from langchain_community.retrievers.tavily_search_api import SearchDepth

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "SearchDepth": "langchain_community.retrievers.tavily_search_api",
    "TavilySearchAPIRetriever": "langchain_community.retrievers",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "SearchDepth",
    "TavilySearchAPIRetriever",
]

```

## Overview

This is a Python source file: `tavily_search_api.py`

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

Look for tests in `tests/` directories matching `test_tavily_search_api.py` or `libs_langchain_langchain_classic_retrievers_tavily_search_api_test.py`
