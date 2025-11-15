# Documentation: utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/utils.py`
- **Type**: .py
- **Size**: 966 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores.utils import (
        DistanceStrategy,
        filter_complex_metadata,
        maximal_marginal_relevance,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "DistanceStrategy": "langchain_community.vectorstores.utils",
    "maximal_marginal_relevance": "langchain_community.vectorstores.utils",
    "filter_complex_metadata": "langchain_community.vectorstores.utils",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "DistanceStrategy",
    "filter_complex_metadata",
    "maximal_marginal_relevance",
]

```

## Overview

This is a Python source file: `utils.py`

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

Look for tests in `tests/` directories matching `test_utils.py` or `libs_langchain_langchain_classic_vectorstores_utils_test.py`
