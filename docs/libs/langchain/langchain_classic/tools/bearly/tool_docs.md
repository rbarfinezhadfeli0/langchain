# Documentation: tool.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/bearly/tool.py`
- **Type**: .py
- **Size**: 965 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import BearlyInterpreterTool
    from langchain_community.tools.bearly.tool import (
        BearlyInterpreterToolArguments,
        FileInfo,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "BearlyInterpreterToolArguments": "langchain_community.tools.bearly.tool",
    "FileInfo": "langchain_community.tools.bearly.tool",
    "BearlyInterpreterTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BearlyInterpreterTool",
    "BearlyInterpreterToolArguments",
    "FileInfo",
]

```

## Overview

This is a Python source file: `tool.py`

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

Look for tests in `tests/` directories matching `test_tool.py` or `libs_langchain_langchain_classic_tools_bearly_tool_test.py`
