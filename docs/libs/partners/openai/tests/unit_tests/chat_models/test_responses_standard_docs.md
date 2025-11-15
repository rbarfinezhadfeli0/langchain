# Documentation: test_responses_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/chat_models/test_responses_standard.py`
- **Type**: .py
- **Size**: 1002 bytes
- **Lines**: 35

## Original Source

```py
"""Standard LangChain interface tests"""

from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests import ChatModelUnitTests

from langchain_openai import ChatOpenAI


class TestOpenAIResponses(ChatModelUnitTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatOpenAI

    @property
    def chat_model_params(self) -> dict:
        return {"use_responses_api": True}

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "OPENAI_API_KEY": "api_key",
                "OPENAI_ORG_ID": "org_id",
                "OPENAI_API_BASE": "api_base",
                "OPENAI_PROXY": "https://proxy.com",
            },
            {},
            {
                "openai_api_key": "api_key",
                "openai_organization": "org_id",
                "openai_api_base": "api_base",
                "openai_proxy": "https://proxy.com",
            },
        )

```

## Overview

This is a Python source file: `test_responses_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Standard LangChain interface tests

## Detailed Analysis

### Classes

#### `TestOpenAIResponses`
- Inherits from: `ChatModelUnitTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
