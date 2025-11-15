# Documentation: test_standard.py

## File Metadata

- **Path**: `libs/partners/fireworks/tests/unit_tests/test_standard.py`
- **Type**: .py
- **Size**: 1109 bytes
- **Lines**: 38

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

## Overview

This is a Python source file: `test_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Standard LangChain interface tests.

## Detailed Analysis

### Classes

#### `TestFireworksStandard`
- Inherits from: `ChatModelUnitTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
