# Documentation: create_draft_message.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/office365/create_draft_message.py`
- **Type**: .py
- **Size**: 913 bytes
- **Lines**: 33

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import O365CreateDraftMessage
    from langchain_community.tools.office365.create_draft_message import (
        CreateDraftMessageSchema,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "CreateDraftMessageSchema": (
        "langchain_community.tools.office365.create_draft_message"
    ),
    "O365CreateDraftMessage": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "CreateDraftMessageSchema",
    "O365CreateDraftMessage",
]

```

## Overview

This is a Python source file: `create_draft_message.py`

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

Look for tests in `tests/` directories matching `test_create_draft_message.py` or `libs_langchain_langchain_classic_tools_office365_create_draft_message_test.py`
