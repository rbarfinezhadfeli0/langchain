# Documentation: file_search.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/file_management/file_search.py`
- **Type**: .py
- **Size**: 823 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import FileSearchTool
    from langchain_community.tools.file_management.file_search import FileSearchInput

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "FileSearchInput": "langchain_community.tools.file_management.file_search",
    "FileSearchTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "FileSearchInput",
    "FileSearchTool",
]

```

## Overview

This is a Python source file: `file_search.py`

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

Look for tests in `tests/` directories matching `test_file_search.py` or `libs_langchain_langchain_classic_tools_file_management_file_search_test.py`
