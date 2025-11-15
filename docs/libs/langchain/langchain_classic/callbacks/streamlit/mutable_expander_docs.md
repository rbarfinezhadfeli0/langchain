# Documentation: mutable_expander.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/callbacks/streamlit/mutable_expander.py`
- **Type**: .py
- **Size**: 945 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.callbacks.streamlit.mutable_expander import (
        ChildRecord,
        ChildType,
        MutableExpander,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "ChildType": "langchain_community.callbacks.streamlit.mutable_expander",
    "ChildRecord": "langchain_community.callbacks.streamlit.mutable_expander",
    "MutableExpander": "langchain_community.callbacks.streamlit.mutable_expander",
}

_import_attribute = create_importer(__file__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "ChildRecord",
    "ChildType",
    "MutableExpander",
]

```

## Overview

This is a Python source file: `mutable_expander.py`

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

Look for tests in `tests/` directories matching `test_mutable_expander.py` or `libs_langchain_langchain_classic_callbacks_streamlit_mutable_expander_test.py`
