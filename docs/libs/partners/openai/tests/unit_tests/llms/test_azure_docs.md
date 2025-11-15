# Documentation: test_azure.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/llms/test_azure.py`
- **Type**: .py
- **Size**: 670 bytes
- **Lines**: 24

## Original Source

```py
from typing import Any

from langchain_openai import AzureOpenAI


def test_azure_model_param(monkeypatch: Any) -> None:
    monkeypatch.delenv("OPENAI_API_BASE", raising=False)
    llm = AzureOpenAI(
        openai_api_key="secret-api-key",  # type: ignore[call-arg]
        azure_endpoint="endpoint",
        api_version="version",
        azure_deployment="gpt-35-turbo-instruct",
    )

    # Test standard tracing params
    ls_params = llm._get_ls_params()
    assert ls_params == {
        "ls_provider": "azure",
        "ls_model_type": "llm",
        "ls_model_name": "gpt-35-turbo-instruct",
        "ls_temperature": 0.7,
        "ls_max_tokens": 256,
    }

```

## Overview

This is a Python source file: `test_azure.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_azure_model_param(monkeypatch: Any)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
