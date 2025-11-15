# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/google_finance/__init__.py`
- **Type**: .py
- **Size**: 730 bytes
- **Lines**: 28

## Original Source

```py
"""Google Finance API Toolkit."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.google_finance.tool import GoogleFinanceQueryRun

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "GoogleFinanceQueryRun": "langchain_community.tools.google_finance.tool",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "GoogleFinanceQueryRun",
]

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Google Finance API Toolkit.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_tools_google_finance___init___test.py`
