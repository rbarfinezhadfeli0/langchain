# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/multion/__init__.py`
- **Type**: .py
- **Size**: 1114 bytes
- **Lines**: 34

## Original Source

```py
"""MutliOn Client API tools."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.multion.close_session import MultionCloseSession
    from langchain_community.tools.multion.create_session import MultionCreateSession
    from langchain_community.tools.multion.update_session import MultionUpdateSession

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "MultionCreateSession": "langchain_community.tools.multion.create_session",
    "MultionUpdateSession": "langchain_community.tools.multion.update_session",
    "MultionCloseSession": "langchain_community.tools.multion.close_session",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "MultionCloseSession",
    "MultionCreateSession",
    "MultionUpdateSession",
]

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

MutliOn Client API tools.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_tools_multion___init___test.py`
