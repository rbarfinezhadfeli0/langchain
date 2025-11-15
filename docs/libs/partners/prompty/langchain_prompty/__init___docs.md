# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/prompty/langchain_prompty/__init__.py`
- **Type**: .py
- **Size**: 390 bytes
- **Lines**: 10

## Original Source

```py
from langchain_prompty.core import InvokerFactory
from langchain_prompty.langchain import create_chat_prompt
from langchain_prompty.parsers import PromptyChatParser
from langchain_prompty.renderers import MustacheRenderer

InvokerFactory().register_renderer("mustache", MustacheRenderer)
InvokerFactory().register_parser("prompty.chat", PromptyChatParser)

__all__ = ["create_chat_prompt"]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_prompty_langchain_prompty___init___test.py`
