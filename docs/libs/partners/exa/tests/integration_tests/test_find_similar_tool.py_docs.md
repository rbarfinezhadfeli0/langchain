# File Documentation: libs/partners/exa/tests/integration_tests/test_find_similar_tool.py

## File Metadata

- **Path**: `libs/partners/exa/tests/integration_tests/test_find_similar_tool.py`
- **Filename**: `test_find_similar_tool.py`
- **Extension**: `.py`
- **Size**: 558 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/exa/tests/integration_tests/test_find_similar_tool.py`.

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

## High-Level Overview

**File**: `libs/partners/exa/tests/integration_tests/test_find_similar_tool.py`

This file contains 19 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_exa import (`

#### Functions

This file defines the following functions:

- `test_similarity_tool()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/exa/tests/integration_tests/test_find_similar_tool.py](../../../../../libs/partners/exa/tests/integration_tests/test_find_similar_tool.py)
- **Keyword Index**: [test_find_similar_tool.py_kw.md](./test_find_similar_tool.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

