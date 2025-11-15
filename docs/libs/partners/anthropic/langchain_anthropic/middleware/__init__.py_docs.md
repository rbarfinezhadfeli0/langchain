# File Documentation: libs/partners/anthropic/langchain_anthropic/middleware/__init__.py

## File Metadata

- **Path**: `libs/partners/anthropic/langchain_anthropic/middleware/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 794 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/anthropic/langchain_anthropic/middleware/__init__.py`.

## Original Source

```py
"""Middleware for Anthropic models."""

from langchain_anthropic.middleware.anthropic_tools import (
    FilesystemClaudeMemoryMiddleware,
    FilesystemClaudeTextEditorMiddleware,
    StateClaudeMemoryMiddleware,
    StateClaudeTextEditorMiddleware,
)
from langchain_anthropic.middleware.bash import ClaudeBashToolMiddleware
from langchain_anthropic.middleware.file_search import (
    StateFileSearchMiddleware,
)
from langchain_anthropic.middleware.prompt_caching import (
    AnthropicPromptCachingMiddleware,
)

__all__ = [
    "AnthropicPromptCachingMiddleware",
    "ClaudeBashToolMiddleware",
    "FilesystemClaudeMemoryMiddleware",
    "FilesystemClaudeTextEditorMiddleware",
    "StateClaudeMemoryMiddleware",
    "StateClaudeTextEditorMiddleware",
    "StateFileSearchMiddleware",
]

```

## High-Level Overview

**File**: `libs/partners/anthropic/langchain_anthropic/middleware/__init__.py`

This file contains 26 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_anthropic.middleware.anthropic_tools import (`
- `langchain_anthropic.middleware.bash import ClaudeBashToolMiddleware`
- `langchain_anthropic.middleware.file_search import (`
- `langchain_anthropic.middleware.prompt_caching import (`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/anthropic/langchain_anthropic/middleware/__init__.py](../../../../../libs/partners/anthropic/langchain_anthropic/middleware/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

