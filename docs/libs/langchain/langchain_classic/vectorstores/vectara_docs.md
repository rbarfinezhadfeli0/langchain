# Documentation: vectara.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/vectara.py`
- **Type**: .py
- **Size**: 793 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores import Vectara
    from langchain_community.vectorstores.vectara import VectaraRetriever

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "Vectara": "langchain_community.vectorstores",
    "VectaraRetriever": "langchain_community.vectorstores.vectara",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Vectara",
    "VectaraRetriever",
]

```

## Overview

This is a Python source file: `vectara.py`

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

Look for tests in `tests/` directories matching `test_vectara.py` or `libs_langchain_langchain_classic_vectorstores_vectara_test.py`
