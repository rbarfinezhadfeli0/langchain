# Documentation: test_public_api.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/document_loaders/parsers/test_public_api.py`
- **Type**: .py
- **Size**: 464 bytes
- **Lines**: 18

## Original Source

```py
from langchain_classic.document_loaders.parsers import __all__


def test_parsers_public_api_correct() -> None:
    """Test public API of parsers for breaking changes."""
    assert set(__all__) == {
        "BS4HTMLParser",
        "DocAIParser",
        "GrobidParser",
        "LanguageParser",
        "OpenAIWhisperParser",
        "PyPDFParser",
        "PDFMinerParser",
        "PyMuPDFParser",
        "PyPDFium2Parser",
        "PDFPlumberParser",
    }

```

## Overview

This is a Python source file: `test_public_api.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test public API of parsers for breaking changes.

## Detailed Analysis

### Functions

#### `test_parsers_public_api_correct()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
