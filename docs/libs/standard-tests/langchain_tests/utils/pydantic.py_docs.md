# File Documentation: libs/standard-tests/langchain_tests/utils/pydantic.py

## File Metadata

- **Path**: `libs/standard-tests/langchain_tests/utils/pydantic.py`
- **Filename**: `pydantic.py`
- **Extension**: `.py`
- **Size**: 341 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/langchain_tests/utils/pydantic.py`.

## Original Source

```py
"""Utilities for working with pydantic models."""


def get_pydantic_major_version() -> int:
    """Get the major version of Pydantic."""
    try:
        import pydantic  # noqa: PLC0415

        return int(pydantic.__version__.split(".")[0])
    except ImportError:
        return 0


PYDANTIC_MAJOR_VERSION = get_pydantic_major_version()

```

## High-Level Overview

**File**: `libs/standard-tests/langchain_tests/utils/pydantic.py`

This file contains 15 lines of code/content.

### Python File Analysis

#### Functions

This file defines the following functions:

- `get_pydantic_major_version()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/langchain_tests/utils/pydantic.py](../../../../libs/standard-tests/langchain_tests/utils/pydantic.py)
- **Keyword Index**: [pydantic.py_kw.md](./pydantic.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

