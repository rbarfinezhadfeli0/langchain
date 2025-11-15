# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/huggingface/langchain_huggingface/embeddings/__init__.py`
- **Type**: .py
- **Size**: 308 bytes
- **Lines**: 12

## Original Source

```py
from langchain_huggingface.embeddings.huggingface import (
    HuggingFaceEmbeddings,  # type: ignore[import-not-found]
)
from langchain_huggingface.embeddings.huggingface_endpoint import (
    HuggingFaceEndpointEmbeddings,
)

__all__ = [
    "HuggingFaceEmbeddings",
    "HuggingFaceEndpointEmbeddings",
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

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_huggingface_langchain_huggingface_embeddings___init___test.py`
