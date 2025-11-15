# File Documentation: libs/langchain_v1/tests/integration_tests/conftest.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/integration_tests/conftest.py`
- **Filename**: `conftest.py`
- **Extension**: `.py`
- **Size**: 905 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/integration_tests/conftest.py`.

## Original Source

```py
from pathlib import Path

import pytest

# Getting the absolute path of the current file's directory
ABS_PATH = Path(__file__).resolve().parent

# Getting the absolute path of the project's root directory
PROJECT_DIR = ABS_PATH.parent.parent


# Loading the .env file if it exists
def _load_env() -> None:
    dotenv_path = PROJECT_DIR / "tests" / "integration_tests" / ".env"
    if dotenv_path.exists():
        from dotenv import load_dotenv

        load_dotenv(dotenv_path)


_load_env()


@pytest.fixture(scope="module")
def test_dir() -> Path:
    return PROJECT_DIR / "tests" / "integration_tests"


# This fixture returns a string containing the path to the cassette directory for the
# current module
@pytest.fixture(scope="module")
def vcr_cassette_dir(request: pytest.FixtureRequest) -> str:
    module = Path(request.module.__file__)
    return str(module.parent / "cassettes" / module.stem)

```

## High-Level Overview

**File**: `libs/langchain_v1/tests/integration_tests/conftest.py`

This file contains 35 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pathlib import Path`
- `pytest`

#### Functions

This file defines the following functions:

- `_load_env()`
- `test_dir()`
- `vcr_cassette_dir(request: pytest.FixtureRequest)`

## Related Files

- **Source**: [libs/langchain_v1/tests/integration_tests/conftest.py](../../../../libs/langchain_v1/tests/integration_tests/conftest.py)
- **Keyword Index**: [conftest.py_kw.md](./conftest.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

