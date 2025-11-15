# Documentation: test_imports.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/embeddings/test_imports.py`
- **Type**: .py
- **Size**: 195 bytes
- **Lines**: 8

## Original Source

```py
from langchain_openai.embeddings import __all__

EXPECTED_ALL = ["OpenAIEmbeddings", "AzureOpenAIEmbeddings"]


def test_all_imports() -> None:
    assert sorted(EXPECTED_ALL) == sorted(__all__)

```

## Overview

This is a Python source file: `test_imports.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_all_imports()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
