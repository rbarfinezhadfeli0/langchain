# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/fireworks/langchain_fireworks/__init__.py`
- **Type**: .py
- **Size**: 319 bytes
- **Lines**: 12

## Original Source

```py
from langchain_fireworks.chat_models import ChatFireworks
from langchain_fireworks.embeddings import FireworksEmbeddings
from langchain_fireworks.llms import Fireworks
from langchain_fireworks.version import __version__

__all__ = [
    "ChatFireworks",
    "Fireworks",
    "FireworksEmbeddings",
    "__version__",
]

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

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_fireworks_langchain_fireworks___init___test.py`
