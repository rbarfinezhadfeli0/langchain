# Documentation: __init__.py

## File Metadata

- **Path**: `libs/standard-tests/langchain_tests/unit_tests/__init__.py`
- **Type**: .py
- **Size**: 643 bytes
- **Lines**: 23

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

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Unit tests for LangChain components.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_standard-tests_langchain_tests_unit_tests___init___test.py`
