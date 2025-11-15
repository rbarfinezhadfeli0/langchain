# File Documentation: libs/langchain/langchain_classic/llms/openai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/openai.py`
- **Filename**: `openai.py`
- **Extension**: `.py`
- **Size**: 893 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/llms/openai.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms import AzureOpenAI, OpenAI, OpenAIChat
    from langchain_community.llms.openai import BaseOpenAI

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "BaseOpenAI": "langchain_community.llms.openai",
    "OpenAI": "langchain_community.llms",
    "AzureOpenAI": "langchain_community.llms",
    "OpenAIChat": "langchain_community.llms",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AzureOpenAI",
    "BaseOpenAI",
    "OpenAI",
    "OpenAIChat",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/llms/openai.py`

This file contains 33 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/llms/openai.py](../../../../libs/langchain/langchain_classic/llms/openai.py)
- **Keyword Index**: [openai.py_kw.md](./openai.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

