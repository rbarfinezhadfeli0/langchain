# Documentation: human.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/callbacks/human.py`
- **Type**: .py
- **Size**: 1005 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.callbacks.human import (
        AsyncHumanApprovalCallbackHandler,
        HumanApprovalCallbackHandler,
        HumanRejectedException,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "HumanRejectedException": "langchain_community.callbacks.human",
    "HumanApprovalCallbackHandler": "langchain_community.callbacks.human",
    "AsyncHumanApprovalCallbackHandler": "langchain_community.callbacks.human",
}

_import_attribute = create_importer(__file__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AsyncHumanApprovalCallbackHandler",
    "HumanApprovalCallbackHandler",
    "HumanRejectedException",
]

```

## Overview

This is a Python source file: `human.py`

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

Look for tests in `tests/` directories matching `test_human.py` or `libs_langchain_langchain_classic_callbacks_human_test.py`
