# Documentation: update_session.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/multion/update_session.py`
- **Type**: .py
- **Size**: 850 bytes
- **Lines**: 31

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.multion.update_session import (
        MultionUpdateSession,
        UpdateSessionSchema,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "UpdateSessionSchema": "langchain_community.tools.multion.update_session",
    "MultionUpdateSession": "langchain_community.tools.multion.update_session",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "MultionUpdateSession",
    "UpdateSessionSchema",
]

```

## Overview

This is a Python source file: `update_session.py`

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

Look for tests in `tests/` directories matching `test_update_session.py` or `libs_langchain_langchain_classic_tools_multion_update_session_test.py`
