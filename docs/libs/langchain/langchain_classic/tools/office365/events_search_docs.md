# Documentation: events_search.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/office365/events_search.py`
- **Type**: .py
- **Size**: 827 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import O365SearchEvents
    from langchain_community.tools.office365.events_search import SearchEventsInput

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "SearchEventsInput": "langchain_community.tools.office365.events_search",
    "O365SearchEvents": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "O365SearchEvents",
    "SearchEventsInput",
]

```

## Overview

This is a Python source file: `events_search.py`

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

Look for tests in `tests/` directories matching `test_events_search.py` or `libs_langchain_langchain_classic_tools_office365_events_search_test.py`
