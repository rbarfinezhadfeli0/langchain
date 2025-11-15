# Documentation: azure_cosmos_db.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/azure_cosmos_db.py`
- **Type**: .py
- **Size**: 881 bytes
- **Lines**: 29

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores import AzureCosmosDBVectorSearch
    from langchain_community.vectorstores.azure_cosmos_db import CosmosDBSimilarityType

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "CosmosDBSimilarityType": "langchain_community.vectorstores.azure_cosmos_db",
    "AzureCosmosDBVectorSearch": "langchain_community.vectorstores",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AzureCosmosDBVectorSearch",
    "CosmosDBSimilarityType",
]

```

## Overview

This is a Python source file: `azure_cosmos_db.py`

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

Look for tests in `tests/` directories matching `test_azure_cosmos_db.py` or `libs_langchain_langchain_classic_vectorstores_azure_cosmos_db_test.py`
