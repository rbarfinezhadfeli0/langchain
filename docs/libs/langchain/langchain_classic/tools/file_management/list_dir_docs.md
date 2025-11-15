# Documentation: list_dir.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/file_management/list_dir.py`
- **Type**: .py
- **Size**: 844 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import ListDirectoryTool
    from langchain_community.tools.file_management.list_dir import DirectoryListingInput

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "DirectoryListingInput": "langchain_community.tools.file_management.list_dir",
    "ListDirectoryTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "DirectoryListingInput",
    "ListDirectoryTool",
]

```

## Overview

This is a Python source file: `list_dir.py`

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

Look for tests in `tests/` directories matching `test_list_dir.py` or `libs_langchain_langchain_classic_tools_file_management_list_dir_test.py`
