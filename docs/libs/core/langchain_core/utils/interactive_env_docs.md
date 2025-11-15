# Documentation: interactive_env.py

## File Metadata

- **Path**: `libs/core/langchain_core/utils/interactive_env.py`
- **Type**: .py
- **Size**: 289 bytes
- **Lines**: 13

## Original Source

```py
"""Utilities for working with interactive environments."""

import sys


def is_interactive_env() -> bool:
    """Determine if running within IPython or Jupyter.

    Returns:
        True if running in an interactive environment, `False` otherwise.
    """
    return hasattr(sys, "ps2")

```

## Overview

This is a Python source file: `interactive_env.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Utilities for working with interactive environments.

## Detailed Analysis

### Functions

#### `is_interactive_env()`
- Returns: `bool`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_interactive_env.py` or `libs_core_langchain_core_utils_interactive_env_test.py`
