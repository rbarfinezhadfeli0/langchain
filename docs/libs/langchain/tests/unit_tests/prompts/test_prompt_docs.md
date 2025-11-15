# Documentation: test_prompt.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/prompts/test_prompt.py`
- **Type**: .py
- **Size**: 177 bytes
- **Lines**: 8

## Original Source

```py
from langchain_classic.prompts.prompt import __all__

EXPECTED_ALL = ["Prompt", "PromptTemplate"]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## Overview

This is a Python source file: `test_prompt.py`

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
