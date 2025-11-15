# Documentation: test_search_tool.py

## File Metadata

- **Path**: `libs/partners/exa/tests/integration_tests/test_search_tool.py`
- **Type**: .py
- **Size**: 1105 bytes
- **Lines**: 35

## Original Source

```py
"""Integration tests for Exa search tool."""

from langchain_exa import (
    ExaSearchResults,  # type: ignore[import-not-found, import-not-found]
)


def test_search_tool() -> None:
    """Test that the Exa search tool works."""
    tool = ExaSearchResults()
    res = tool.invoke({"query": "best time to visit japan", "num_results": 5})
    print(res)  # noqa: T201
    assert not isinstance(res, str)  # str means error for this tool\


def test_search_tool_advanced_features() -> None:
    """Test advanced features of the Exa search tool."""
    tool = ExaSearchResults()
    res = tool.invoke(
        {
            "query": "best time to visit japan",
            "num_results": 3,
            "text_contents_options": {"max_characters": 1000},
            "summary": True,
            "type": "auto",
        }
    )
    print(res)  # noqa: T201
    assert not isinstance(res, str)  # str means error for this tool
    assert len(res.results) == 3
    # Verify summary exists
    assert hasattr(res.results[0], "summary")
    # Verify text was limited
    assert len(res.results[0].text) <= 1000

```

## Overview

This is a Python source file: `test_search_tool.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Integration tests for Exa search tool.

## Detailed Analysis

### Functions

#### `test_search_tool()`
- Returns: `None`

#### `test_search_tool_advanced_features()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
