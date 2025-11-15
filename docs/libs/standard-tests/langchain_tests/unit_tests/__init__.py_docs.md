# File Documentation: libs/standard-tests/langchain_tests/unit_tests/__init__.py

## File Metadata

- **Path**: `libs/standard-tests/langchain_tests/unit_tests/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 643 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/langchain_tests/unit_tests/__init__.py`.

## Original Source

```py
"""Unit tests for LangChain components."""

# ruff: noqa: E402
import pytest

# Rewrite assert statements for test suite so that implementations can
# see the full error message from failed asserts.
# https://docs.pytest.org/en/7.1.x/how-to/writing_plugins.html#assertion-rewriting
modules = [
    "chat_models",
    "embeddings",
    "tools",
]

for module in modules:
    pytest.register_assert_rewrite(f"langchain_tests.unit_tests.{module}")

from .chat_models import ChatModelUnitTests
from .embeddings import EmbeddingsUnitTests
from .tools import ToolsUnitTests

__all__ = ["ChatModelUnitTests", "EmbeddingsUnitTests", "ToolsUnitTests"]

```

## High-Level Overview

**File**: `libs/standard-tests/langchain_tests/unit_tests/__init__.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `.chat_models import ChatModelUnitTests`
- `.embeddings import EmbeddingsUnitTests`
- `.tools import ToolsUnitTests`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/langchain_tests/unit_tests/__init__.py](../../../../libs/standard-tests/langchain_tests/unit_tests/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

