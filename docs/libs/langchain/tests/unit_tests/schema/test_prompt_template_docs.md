# Documentation: test_prompt_template.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_prompt_template.py`
- **Type**: .py
- **Size**: 198 bytes
- **Lines**: 8

## Original Source

```py
from langchain_classic.schema.prompt_template import __all__

EXPECTED_ALL = ["BasePromptTemplate", "format_document"]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## Overview

This is a Python source file: `test_prompt_template.py`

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
