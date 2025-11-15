# File Documentation: libs/langchain/langchain_classic/adapters/openai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/adapters/openai.py`
- **Filename**: `openai.py`
- **Extension**: `.py`
- **Size**: 2,004 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/adapters/openai.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.adapters.openai import (
        Chat,
        ChatCompletion,
        ChatCompletionChunk,
        ChatCompletions,
        Choice,
        ChoiceChunk,
        Completions,
        IndexableBaseModel,
        chat,
        convert_dict_to_message,
        convert_message_to_dict,
        convert_messages_for_finetuning,
        convert_openai_messages,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
MODULE_LOOKUP = {
    "IndexableBaseModel": "langchain_community.adapters.openai",
    "Choice": "langchain_community.adapters.openai",
    "ChatCompletions": "langchain_community.adapters.openai",
    "ChoiceChunk": "langchain_community.adapters.openai",
    "ChatCompletionChunk": "langchain_community.adapters.openai",
    "convert_dict_to_message": "langchain_community.adapters.openai",
    "convert_message_to_dict": "langchain_community.adapters.openai",
    "convert_openai_messages": "langchain_community.adapters.openai",
    "ChatCompletion": "langchain_community.adapters.openai",
    "convert_messages_for_finetuning": "langchain_community.adapters.openai",
    "Completions": "langchain_community.adapters.openai",
    "Chat": "langchain_community.adapters.openai",
    "chat": "langchain_community.adapters.openai",
}

_import_attribute = create_importer(__file__, deprecated_lookups=MODULE_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Chat",
    "ChatCompletion",
    "ChatCompletionChunk",
    "ChatCompletions",
    "Choice",
    "ChoiceChunk",
    "Completions",
    "IndexableBaseModel",
    "chat",
    "convert_dict_to_message",
    "convert_message_to_dict",
    "convert_messages_for_finetuning",
    "convert_openai_messages",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/adapters/openai.py`

This file contains 64 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/adapters/openai.py](../../../../libs/langchain/langchain_classic/adapters/openai.py)
- **Keyword Index**: [openai.py_kw.md](./openai.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

