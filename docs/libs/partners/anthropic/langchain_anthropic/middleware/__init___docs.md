# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/anthropic/langchain_anthropic/middleware/__init__.py`
- **Type**: .py
- **Size**: 794 bytes
- **Lines**: 26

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

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Middleware for Anthropic models.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_anthropic_langchain_anthropic_middleware___init___test.py`
