# Documentation: opaqueprompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/utilities/opaqueprompts.py`
- **Type**: .py
- **Size**: 747 bytes
- **Lines**: 28

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.utilities.opaqueprompts import desanitize, sanitize

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "sanitize": "langchain_community.utilities.opaqueprompts",
    "desanitize": "langchain_community.utilities.opaqueprompts",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "desanitize",
    "sanitize",
]

```

## Overview

This is a Python source file: `opaqueprompts.py`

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

Look for tests in `tests/` directories matching `test_opaqueprompts.py` or `libs_langchain_langchain_classic_utilities_opaqueprompts_test.py`
