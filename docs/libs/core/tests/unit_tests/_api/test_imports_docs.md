# Documentation: test_imports.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/_api/test_imports.py`
- **Type**: .py
- **Size**: 472 bytes
- **Lines**: 20

## Original Source

```py
from langchain_core._api import __all__

EXPECTED_ALL = [
    "beta",
    "deprecated",
    "LangChainBetaWarning",
    "LangChainDeprecationWarning",
    "suppress_langchain_beta_warning",
    "surface_langchain_beta_warnings",
    "suppress_langchain_deprecation_warning",
    "surface_langchain_deprecation_warnings",
    "warn_deprecated",
    "as_import_path",
    "get_relative_path",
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
