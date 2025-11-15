# Documentation: doctran_text_qa.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_transformers/doctran_text_qa.py`
- **Type**: .py
- **Size**: 684 bytes
- **Lines**: 26

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_transformers import DoctranQATransformer

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "DoctranQATransformer": "langchain_community.document_transformers",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "DoctranQATransformer",
]

```

## Overview

This is a Python source file: `doctran_text_qa.py`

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

Look for tests in `tests/` directories matching `test_doctran_text_qa.py` or `libs_langchain_langchain_classic_document_transformers_doctran_text_qa_test.py`
