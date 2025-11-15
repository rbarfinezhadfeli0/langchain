# File Documentation: libs/langchain/langchain_classic/retrievers/kendra.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/kendra.py`
- **Filename**: `kendra.py`
- **Extension**: `.py`
- **Size**: 2,243 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/retrievers/kendra.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.retrievers import AmazonKendraRetriever
    from langchain_community.retrievers.kendra import (
        AdditionalResultAttribute,
        AdditionalResultAttributeValue,
        DocumentAttribute,
        DocumentAttributeValue,
        Highlight,
        QueryResult,
        QueryResultItem,
        ResultItem,
        RetrieveResult,
        RetrieveResultItem,
        TextWithHighLights,
        clean_excerpt,
        combined_text,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "clean_excerpt": "langchain_community.retrievers.kendra",
    "combined_text": "langchain_community.retrievers.kendra",
    "Highlight": "langchain_community.retrievers.kendra",
    "TextWithHighLights": "langchain_community.retrievers.kendra",
    "AdditionalResultAttributeValue": "langchain_community.retrievers.kendra",
    "AdditionalResultAttribute": "langchain_community.retrievers.kendra",
    "DocumentAttributeValue": "langchain_community.retrievers.kendra",
    "DocumentAttribute": "langchain_community.retrievers.kendra",
    "ResultItem": "langchain_community.retrievers.kendra",
    "QueryResultItem": "langchain_community.retrievers.kendra",
    "RetrieveResultItem": "langchain_community.retrievers.kendra",
    "QueryResult": "langchain_community.retrievers.kendra",
    "RetrieveResult": "langchain_community.retrievers.kendra",
    "AmazonKendraRetriever": "langchain_community.retrievers",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AdditionalResultAttribute",
    "AdditionalResultAttributeValue",
    "AmazonKendraRetriever",
    "DocumentAttribute",
    "DocumentAttributeValue",
    "Highlight",
    "QueryResult",
    "QueryResultItem",
    "ResultItem",
    "RetrieveResult",
    "RetrieveResultItem",
    "TextWithHighLights",
    "clean_excerpt",
    "combined_text",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/retrievers/kendra.py`

This file contains 67 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/retrievers/kendra.py](../../../../libs/langchain/langchain_classic/retrievers/kendra.py)
- **Keyword Index**: [kendra.py_kw.md](./kendra.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

