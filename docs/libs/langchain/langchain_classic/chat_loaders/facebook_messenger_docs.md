# Documentation: facebook_messenger.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chat_loaders/facebook_messenger.py`
- **Type**: .py
- **Size**: 892 bytes
- **Lines**: 33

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

## Overview

This is a Python source file: `facebook_messenger.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_facebook_messenger.py` or `libs_langchain_langchain_classic_chat_loaders_facebook_messenger_test.py`
