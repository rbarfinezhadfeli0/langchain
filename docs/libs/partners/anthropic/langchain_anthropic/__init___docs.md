# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/anthropic/langchain_anthropic/__init__.py`
- **Type**: .py
- **Size**: 294 bytes
- **Lines**: 14

## Original Source

```py
"""Claude (Anthropic) partner package for LangChain."""

from langchain_anthropic.chat_models import (
    ChatAnthropic,
    convert_to_anthropic_tool,
)
from langchain_anthropic.llms import AnthropicLLM

__all__ = [
    "AnthropicLLM",
    "ChatAnthropic",
    "convert_to_anthropic_tool",
]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Claude (Anthropic) partner package for LangChain.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_anthropic_langchain_anthropic___init___test.py`
