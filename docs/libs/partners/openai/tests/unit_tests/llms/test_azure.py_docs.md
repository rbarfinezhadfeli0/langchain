# File Documentation: libs/partners/openai/tests/unit_tests/llms/test_azure.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/llms/test_azure.py`
- **Filename**: `test_azure.py`
- **Extension**: `.py`
- **Size**: 670 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/llms/test_azure.py`.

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

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/llms/test_azure.py`

This file contains 24 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_openai import AzureOpenAI`

#### Functions

This file defines the following functions:

- `test_azure_model_param(monkeypatch: Any)`

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/llms/test_azure.py](../../../../../../libs/partners/openai/tests/unit_tests/llms/test_azure.py)
- **Keyword Index**: [test_azure.py_kw.md](./test_azure.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

