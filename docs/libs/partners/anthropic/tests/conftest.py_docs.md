# File Documentation: libs/partners/anthropic/tests/conftest.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/conftest.py`
- **Filename**: `conftest.py`
- **Extension**: `.py`
- **Size**: 1,182 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/anthropic/tests/conftest.py`.

## Original Source

```py
from typing import Any

import pytest
from langchain_tests.conftest import CustomPersister, CustomSerializer
from langchain_tests.conftest import (
    _base_vcr_config as _base_vcr_config,  # noqa: PLC0414
)
from vcr import VCR  # type: ignore[import-untyped]


def remove_request_headers(request: Any) -> Any:
    for k in request.headers:
        request.headers[k] = "**REDACTED**"
    return request


def remove_response_headers(response: dict) -> dict:
    for k in response["headers"]:
        response["headers"][k] = "**REDACTED**"
    return response


@pytest.fixture(scope="session")
def vcr_config(_base_vcr_config: dict) -> dict:  # noqa: F811
    """Extend the default configuration coming from langchain_tests."""
    config = _base_vcr_config.copy()
    config["before_record_request"] = remove_request_headers
    config["before_record_response"] = remove_response_headers
    config["serializer"] = "yaml.gz"
    config["path_transformer"] = VCR.ensure_suffix(".yaml.gz")

    return config


def pytest_recording_configure(config: dict, vcr: VCR) -> None:
    vcr.register_persister(CustomPersister())
    vcr.register_serializer("yaml.gz", CustomSerializer())

```

## High-Level Overview

**File**: `libs/partners/anthropic/tests/conftest.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `pytest`
- `langchain_tests.conftest import CustomPersister, CustomSerializer`
- `langchain_tests.conftest import (`
- `vcr import VCR  # type: ignore[import-untyped]`

#### Functions

This file defines the following functions:

- `remove_request_headers(request: Any)`
- `remove_response_headers(response: dict)`
- `vcr_config(_base_vcr_config: dict)`
- `pytest_recording_configure(config: dict, vcr: VCR)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/anthropic/tests/conftest.py](../../../../libs/partners/anthropic/tests/conftest.py)
- **Keyword Index**: [conftest.py_kw.md](./conftest.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

