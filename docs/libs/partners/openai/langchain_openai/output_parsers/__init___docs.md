# Documentation: __init__.py

## File Metadata

- **Path**: `libs/partners/openai/langchain_openai/output_parsers/__init__.py`
- **Type**: .py
- **Size**: 269 bytes
- **Lines**: 10

## Original Source

```py
"""Output parsers for OpenAI tools."""

from langchain_core.output_parsers.openai_tools import (
    JsonOutputKeyToolsParser,
    JsonOutputToolsParser,
    PydanticToolsParser,
)

__all__ = ["JsonOutputKeyToolsParser", "JsonOutputToolsParser", "PydanticToolsParser"]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Output parsers for OpenAI tools.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_partners_openai_langchain_openai_output_parsers___init___test.py`
