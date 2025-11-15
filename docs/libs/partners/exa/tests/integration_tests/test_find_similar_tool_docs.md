# Documentation: test_find_similar_tool.py

## File Metadata

- **Path**: `libs/partners/exa/tests/integration_tests/test_find_similar_tool.py`
- **Type**: .py
- **Size**: 558 bytes
- **Lines**: 19

## Original Source

```py
"""Integration tests for Exa find similar tool."""

from langchain_exa import (
    ExaFindSimilarResults,  # type: ignore[import-not-found, import-not-found]
)


def test_similarity_tool() -> None:
    """Test that the Exa find similar tool works."""
    tool = ExaFindSimilarResults()
    res = tool.invoke(
        {
            "url": "https://boutiquejapan.com/when-is-the-best-time-of-year-to-visit-japan/",
            "num_results": 5,
        }
    )
    print(res)  # noqa: T201
    assert not isinstance(res, str)  # str means error for this tool

```

## Overview

This is a Python source file: `test_find_similar_tool.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Integration tests for Exa find similar tool.

## Detailed Analysis

### Functions

#### `test_similarity_tool()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
