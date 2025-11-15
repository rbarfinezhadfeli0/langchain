# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/huggingface/langchain_huggingface/llms/__init__.py`
- **Type**: .py
- **Size**: 272 bytes
- **Lines**: 10

## Original Source

```py
from langchain_huggingface.llms.huggingface_endpoint import (
    HuggingFaceEndpoint,  # type: ignore[import-not-found]
)
from langchain_huggingface.llms.huggingface_pipeline import HuggingFacePipeline

__all__ = [
    "HuggingFaceEndpoint",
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

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_huggingface_langchain_huggingface_llms___init___test.py`
