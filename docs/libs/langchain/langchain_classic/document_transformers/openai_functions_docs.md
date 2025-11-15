# Documentation: openai_functions.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_transformers/openai_functions.py`
- **Type**: .py
- **Size**: 937 bytes
- **Lines**: 33

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_transformers import OpenAIMetadataTagger
    from langchain_community.document_transformers.openai_functions import (
        create_metadata_tagger,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "OpenAIMetadataTagger": "langchain_community.document_transformers",
    "create_metadata_tagger": (
        "langchain_community.document_transformers.openai_functions"
    ),
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "OpenAIMetadataTagger",
    "create_metadata_tagger",
]

```

## Overview

This is a Python source file: `openai_functions.py`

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

Look for tests in `tests/` directories matching `test_openai_functions.py` or `libs_langchain_langchain_classic_document_transformers_openai_functions_test.py`
