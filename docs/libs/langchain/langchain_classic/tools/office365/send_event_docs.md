# Documentation: send_event.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/office365/send_event.py`
- **Type**: .py
- **Size**: 806 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import O365SendEvent
    from langchain_community.tools.office365.send_event import SendEventSchema

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "SendEventSchema": "langchain_community.tools.office365.send_event",
    "O365SendEvent": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "O365SendEvent",
    "SendEventSchema",
]

```

## Overview

This is a Python source file: `send_event.py`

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

Look for tests in `tests/` directories matching `test_send_event.py` or `libs_langchain_langchain_classic_tools_office365_send_event_test.py`
