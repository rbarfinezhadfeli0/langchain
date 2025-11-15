# Documentation: write.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/file_management/write.py`
- **Type**: .py
- **Size**: 805 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import WriteFileTool
    from langchain_community.tools.file_management.write import WriteFileInput

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "WriteFileInput": "langchain_community.tools.file_management.write",
    "WriteFileTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "WriteFileInput",
    "WriteFileTool",
]

```

## Overview

This is a Python source file: `write.py`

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

Look for tests in `tests/` directories matching `test_write.py` or `libs_langchain_langchain_classic_tools_file_management_write_test.py`
