# Documentation: tools.py

## File Metadata

- **Path**: `libs/partners/openai/langchain_openai/output_parsers/tools.py`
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

This is a Python source file: `tools.py`

- Imports external modules

### Module Documentation

Output parsers for OpenAI tools.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_tools.py` or `libs_partners_openai_langchain_openai_output_parsers_tools_test.py`
