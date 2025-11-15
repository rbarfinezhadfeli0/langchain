# Documentation: myscale.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/myscale.py`
- **Type**: .py
- **Size**: 898 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores import MyScale, MyScaleSettings
    from langchain_community.vectorstores.myscale import MyScaleWithoutJSON

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "MyScaleSettings": "langchain_community.vectorstores",
    "MyScale": "langchain_community.vectorstores",
    "MyScaleWithoutJSON": "langchain_community.vectorstores.myscale",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "MyScale",
    "MyScaleSettings",
    "MyScaleWithoutJSON",
]

```

## Overview

This is a Python source file: `myscale.py`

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

Look for tests in `tests/` directories matching `test_myscale.py` or `libs_langchain_langchain_classic_vectorstores_myscale_test.py`
