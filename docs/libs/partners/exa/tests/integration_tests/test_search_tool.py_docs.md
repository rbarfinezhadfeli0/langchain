# File Documentation: libs/partners/exa/tests/integration_tests/test_search_tool.py

## File Metadata

- **Path**: `libs/partners/exa/tests/integration_tests/test_search_tool.py`
- **Filename**: `test_search_tool.py`
- **Extension**: `.py`
- **Size**: 1,105 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/exa/tests/integration_tests/test_search_tool.py`.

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

## High-Level Overview

**File**: `libs/partners/exa/tests/integration_tests/test_search_tool.py`

This file contains 35 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_exa import (`

#### Functions

This file defines the following functions:

- `test_search_tool()`
- `test_search_tool_advanced_features()`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/exa/tests/integration_tests/test_search_tool.py](../../../../../libs/partners/exa/tests/integration_tests/test_search_tool.py)
- **Keyword Index**: [test_search_tool.py_kw.md](./test_search_tool.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

