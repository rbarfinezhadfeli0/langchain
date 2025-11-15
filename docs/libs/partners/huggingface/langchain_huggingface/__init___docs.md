# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/huggingface/langchain_huggingface/__init__.py`
- **Type**: .py
- **Size**: 467 bytes
- **Lines**: 20

## Original Source

```py
from langchain_huggingface.chat_models import (
    ChatHuggingFace,  # type: ignore[import-not-found]
)
from langchain_huggingface.embeddings import (
    HuggingFaceEmbeddings,
    HuggingFaceEndpointEmbeddings,
)
from langchain_huggingface.llms import (
    HuggingFaceEndpoint,
    HuggingFacePipeline,
)

__all__ = [
    "ChatHuggingFace",
    "HuggingFaceEmbeddings",
    "HuggingFaceEndpoint",
    "HuggingFaceEndpointEmbeddings",
    "HuggingFacePipeline",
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

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_huggingface_langchain_huggingface___init___test.py`
