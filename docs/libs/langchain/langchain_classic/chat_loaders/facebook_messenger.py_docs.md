# File Documentation: libs/langchain/langchain_classic/chat_loaders/facebook_messenger.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chat_loaders/facebook_messenger.py`
- **Filename**: `facebook_messenger.py`
- **Extension**: `.py`
- **Size**: 892 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chat_loaders/facebook_messenger.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api.module_import import create_importer

if TYPE_CHECKING:
    from langchain_community.chat_loaders.facebook_messenger import (
        FolderFacebookMessengerChatLoader,
        SingleFileFacebookMessengerChatLoader,
    )

module_lookup = {
    "SingleFileFacebookMessengerChatLoader": (
        "langchain_community.chat_loaders.facebook_messenger"
    ),
    "FolderFacebookMessengerChatLoader": (
        "langchain_community.chat_loaders.facebook_messenger"
    ),
}

# Temporary code for backwards compatibility for deprecated imports.
# This will eventually be removed.
import_lookup = create_importer(
    __package__,
    deprecated_lookups=module_lookup,
)


def __getattr__(name: str) -> Any:
    return import_lookup(name)


__all__ = ["FolderFacebookMessengerChatLoader", "SingleFileFacebookMessengerChatLoader"]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chat_loaders/facebook_messenger.py`

This file contains 33 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api.module_import import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

## Related Files

- **Source**: [libs/langchain/langchain_classic/chat_loaders/facebook_messenger.py](../../../../libs/langchain/langchain_classic/chat_loaders/facebook_messenger.py)
- **Keyword Index**: [facebook_messenger.py_kw.md](./facebook_messenger.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

