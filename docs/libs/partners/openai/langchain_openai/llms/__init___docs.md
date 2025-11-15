# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/openai/langchain_openai/llms/__init__.py`
- **Type**: .py
- **Size**: 218 bytes
- **Lines**: 7

## Original Source

```py
"""Module for OpenAI large language models. Chat models are in `chat_models/`."""

from langchain_openai.llms.azure import AzureOpenAI
from langchain_openai.llms.base import OpenAI

__all__ = ["AzureOpenAI", "OpenAI"]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Module for OpenAI large language models. Chat models are in `chat_models/`.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_openai_langchain_openai_llms___init___test.py`
