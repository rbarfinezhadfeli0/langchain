# Documentation: data.py

## File Metadata

- **Path**: `libs/langchain/tests/data.py`
- **Type**: .py
- **Size**: 353 bytes
- **Lines**: 13

## Original Source

```py
"""Module defines common test data."""

from pathlib import Path

_THIS_DIR = Path(__file__).parent

_EXAMPLES_DIR = _THIS_DIR / "integration_tests" / "examples"

# Paths to test PDF files
HELLO_PDF = _EXAMPLES_DIR / "hello.pdf"
LAYOUT_PARSER_PAPER_PDF = _EXAMPLES_DIR / "layout-parser-paper.pdf"
DUPLICATE_CHARS = _EXAMPLES_DIR / "duplicate-chars.pdf"

```

## Overview

This is a Python source file: `data.py`

- Imports external modules

### Module Documentation

Module defines common test data.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_data.py` or `libs_langchain_tests_data_test.py`
