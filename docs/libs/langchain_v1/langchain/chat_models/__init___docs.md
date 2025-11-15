# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain_v1/langchain/chat_models/__init__.py`
- **Type**: .py
- **Size**: 286 bytes
- **Lines**: 8

## Original Source

```py
"""Entrypoint to using [chat models](https://docs.langchain.com/oss/python/langchain/models) in LangChain."""  # noqa: E501

from langchain_core.language_models import BaseChatModel

from langchain.chat_models.base import init_chat_model

__all__ = ["BaseChatModel", "init_chat_model"]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Entrypoint to using [chat models](https://docs.langchain.com/oss/python/langchain/models) in LangChain.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_v1_langchain_chat_models___init___test.py`
