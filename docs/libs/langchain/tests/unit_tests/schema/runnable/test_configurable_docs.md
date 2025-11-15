# Documentation: test_configurable.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/runnable/test_configurable.py`
- **Type**: .py
- **Size**: 303 bytes
- **Lines**: 14

## Original Source

```py
from langchain_classic.schema.runnable.configurable import __all__

EXPECTED_ALL = [
    "DynamicRunnable",
    "RunnableConfigurableAlternatives",
    "RunnableConfigurableFields",
    "StrEnum",
    "make_options_spec",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## Overview

This is a Python source file: `test_configurable.py`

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
