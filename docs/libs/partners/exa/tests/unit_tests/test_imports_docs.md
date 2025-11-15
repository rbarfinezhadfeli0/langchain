# Documentation: test_imports.py

## File Metadata

- **Path**: `libs/partners/exa/tests/unit_tests/test_imports.py`
- **Type**: .py
- **Size**: 439 bytes
- **Lines**: 17

## Original Source

```py
"""Unit tests for imports in `langchain_exa`."""

from langchain_exa import __all__  # type: ignore[import-not-found, import-not-found]

EXPECTED_ALL = [
    "ExaSearchResults",
    "ExaSearchRetriever",
    "HighlightsContentsOptions",
    "TextContentsOptions",
    "ExaFindSimilarResults",
]


def test_all_imports() -> None:
    """Test that all expected imports are in `__all__`."""
    assert sorted(EXPECTED_ALL) == sorted(__all__)

```

## Overview

This is a Python source file: `test_imports.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Unit tests for imports in `langchain_exa`.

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
