# File Documentation: libs/langchain_v1/tests/unit_tests/test_dependencies.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/test_dependencies.py`
- **Filename**: `test_dependencies.py`
- **Extension**: `.py`
- **Size**: 1,093 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/test_dependencies.py`.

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

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/test_dependencies.py`

This file contains 34 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Mapping`
- `pathlib import Path`
- `typing import Any`
- `pytest`
- `toml`
- `packaging.requirements import Requirement`

#### Functions

This file defines the following functions:

- `uv_conf()`
- `test_required_dependencies(uv_conf: Mapping[str, Any])`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/test_dependencies.py](../../../../libs/langchain_v1/tests/unit_tests/test_dependencies.py)
- **Keyword Index**: [test_dependencies.py_kw.md](./test_dependencies.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

