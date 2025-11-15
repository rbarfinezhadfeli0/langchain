# Documentation: sql_database.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/sql_database.py`
- **Type**: .py
- **Size**: 672 bytes
- **Lines**: 26

## Original Source

```py
"""Keep here for backwards compatibility."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.utilities import SQLDatabase

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"SQLDatabase": "langchain_community.utilities"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "SQLDatabase",
]

```

## Overview

This is a Python source file: `sql_database.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Keep here for backwards compatibility.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_sql_database.py` or `libs_langchain_langchain_classic_sql_database_test.py`
