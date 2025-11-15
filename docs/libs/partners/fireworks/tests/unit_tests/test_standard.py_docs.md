# File Documentation: libs/partners/fireworks/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/fireworks/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 1,109 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/fireworks/tests/unit_tests/test_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests."""

from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests import (  # type: ignore[import-not-found]
    ChatModelUnitTests,  # type: ignore[import-not-found]
)

from langchain_fireworks import ChatFireworks


class TestFireworksStandard(ChatModelUnitTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatFireworks

    @property
    def chat_model_params(self) -> dict:
        return {
            "model": "accounts/fireworks/models/llama-v3p1-70b-instruct",
            "api_key": "test_api_key",
        }

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "FIREWORKS_API_KEY": "api_key",
                "FIREWORKS_API_BASE": "https://base.com",
            },
            {
                "model": "accounts/fireworks/models/llama-v3p1-70b-instruct",
            },
            {
                "fireworks_api_key": "api_key",
                "fireworks_api_base": "https://base.com",
            },
        )

```

## High-Level Overview

**File**: `libs/partners/fireworks/tests/unit_tests/test_standard.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.unit_tests import (  # type: ignore[import-not-found]`
- `langchain_fireworks import ChatFireworks`

#### Classes

This file defines the following classes:

- `TestFireworksStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/fireworks/tests/unit_tests/test_standard.py](../../../../../libs/partners/fireworks/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

