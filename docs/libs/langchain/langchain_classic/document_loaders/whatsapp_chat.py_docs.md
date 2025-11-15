# File Documentation: libs/langchain/langchain_classic/document_loaders/whatsapp_chat.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/document_loaders/whatsapp_chat.py`
- **Filename**: `whatsapp_chat.py`
- **Extension**: `.py`
- **Size**: 854 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/document_loaders/whatsapp_chat.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.document_loaders import WhatsAppChatLoader
    from langchain_community.document_loaders.whatsapp_chat import concatenate_rows

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "concatenate_rows": "langchain_community.document_loaders.whatsapp_chat",
    "WhatsAppChatLoader": "langchain_community.document_loaders",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "WhatsAppChatLoader",
    "concatenate_rows",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/document_loaders/whatsapp_chat.py`

This file contains 29 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/document_loaders/whatsapp_chat.py](../../../../libs/langchain/langchain_classic/document_loaders/whatsapp_chat.py)
- **Keyword Index**: [whatsapp_chat.py_kw.md](./whatsapp_chat.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

