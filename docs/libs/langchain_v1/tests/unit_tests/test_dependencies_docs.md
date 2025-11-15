# Documentation: test_dependencies.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/test_dependencies.py`
- **Type**: .py
- **Size**: 1093 bytes
- **Lines**: 34

## Original Source

```py
"""A unit test meant to catch accidental introduction of non-optional dependencies."""

from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pytest
import toml
from packaging.requirements import Requirement

HERE = Path(__file__).parent

PYPROJECT_TOML = HERE / "../../pyproject.toml"


@pytest.fixture
def uv_conf() -> dict[str, Any]:
    """Load the pyproject.toml file."""
    with PYPROJECT_TOML.open() as f:
        return toml.load(f)


def test_required_dependencies(uv_conf: Mapping[str, Any]) -> None:
    """A test that checks if a new non-optional dependency is being introduced.

    If this test is triggered, it means that a contributor is trying to introduce a new
    required dependency. This should be avoided in most situations.
    """
    # Get the dependencies from the [tool.poetry.dependencies] section
    dependencies = uv_conf["project"]["dependencies"]
    required_dependencies = {Requirement(dep).name for dep in dependencies}

    assert sorted(required_dependencies) == sorted(["langchain-core", "langgraph", "pydantic"])

```

## Overview

This is a Python source file: `test_dependencies.py`

- Contains function definitions
- Imports external modules

### Module Documentation

A unit test meant to catch accidental introduction of non-optional dependencies.

## Detailed Analysis

### Functions

#### `uv_conf()`
- Returns: `dict[str, Any]`

#### `test_required_dependencies(uv_conf: Mapping[str, Any])`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
