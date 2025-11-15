# Documentation: conftest.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/conftest.py`
- **Type**: .py
- **Size**: 1182 bytes
- **Lines**: 38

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

## Overview

This is a Python source file: `conftest.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Extend the default configuration coming from langchain_tests.

## Detailed Analysis

### Functions

#### `remove_request_headers(request: Any)`
- Returns: `Any`

#### `remove_response_headers(response: dict)`
- Returns: `dict`

#### `vcr_config(_base_vcr_config: dict)`
- Returns: `dict`

#### `pytest_recording_configure(config: dict, vcr: VCR)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
