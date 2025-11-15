# File Documentation: libs/langchain/langchain_classic/document_loaders/parsers/docai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/parsers/docai.py`
- **Filename**: `docai.py`
- **Extension**: `.py`
- **Size**: 829 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/document_loaders/parsers/docai.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_loaders.parsers.docai import (
        DocAIParser,
        DocAIParsingResults,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "DocAIParsingResults": "langchain_community.document_loaders.parsers.docai",
    "DocAIParser": "langchain_community.document_loaders.parsers.docai",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "DocAIParser",
    "DocAIParsingResults",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/document_loaders/parsers/docai.py`

This file contains 31 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/document_loaders/parsers/docai.py](../../../../../libs/langchain/langchain_classic/document_loaders/parsers/docai.py)
- **Keyword Index**: [docai.py_kw.md](./docai.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

