# File Documentation: libs/partners/deepseek/langchain_deepseek/__init__.py

## File Metadata

- **Path**: `libs/partners/deepseek/langchain_deepseek/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 421 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/deepseek/langchain_deepseek/__init__.py`.

## Original Source

```py
"""LangChain DeepSeek integration."""

from importlib import metadata

from langchain_deepseek.chat_models import ChatDeepSeek

try:
    __version__ = metadata.version(__package__)
except metadata.PackageNotFoundError:
    # Case where package metadata is not available.
    __version__ = ""
del metadata  # optional, avoids polluting the results of dir(__package__)

__all__ = [
    "ChatDeepSeek",
    "__version__",
]

```

## High-Level Overview

**File**: `libs/partners/deepseek/langchain_deepseek/__init__.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib import metadata`
- `langchain_deepseek.chat_models import ChatDeepSeek`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/deepseek/langchain_deepseek/__init__.py](../../../../libs/partners/deepseek/langchain_deepseek/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

