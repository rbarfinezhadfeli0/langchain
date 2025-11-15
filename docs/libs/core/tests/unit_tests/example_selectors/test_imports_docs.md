# Documentation: test_imports.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/example_selectors/test_imports.py`
- **Type**: .py
- **Size**: 318 bytes
- **Lines**: 14

## Original Source

```py
from langchain_core.example_selectors import __all__

EXPECTED_ALL = [
    "BaseExampleSelector",
    "LengthBasedExampleSelector",
    "MaxMarginalRelevanceExampleSelector",
    "SemanticSimilarityExampleSelector",
    "sorted_values",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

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
