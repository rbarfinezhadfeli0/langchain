# Documentation: ai21.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/ai21.py`
- **Type**: .py
- **Size**: 743 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms import AI21
    from langchain_community.llms.ai21 import AI21PenaltyData

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "AI21PenaltyData": "langchain_community.llms.ai21",
    "AI21": "langchain_community.llms",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AI21",
    "AI21PenaltyData",
]

```

## Overview

This is a Python source file: `ai21.py`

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

Look for tests in `tests/` directories matching `test_ai21.py` or `libs_langchain_langchain_classic_llms_ai21_test.py`
