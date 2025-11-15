# Documentation: test_chat_models_standard.py

## File Metadata

- **Path**: `libs/partners/perplexity/tests/unit_tests/test_chat_models_standard.py`
- **Type**: .py
- **Size**: 512 bytes
- **Lines**: 17

## Original Source

```py
"""Test Perplexity Chat API wrapper."""

from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests import ChatModelUnitTests

from langchain_perplexity import ChatPerplexity


class TestPerplexityStandard(ChatModelUnitTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatPerplexity

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return ({"PPLX_API_KEY": "api_key"}, {}, {"pplx_api_key": "api_key"})

```

## Overview

This is a Python source file: `test_chat_models_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test Perplexity Chat API wrapper.

## Detailed Analysis

### Classes

#### `TestPerplexityStandard`
- Inherits from: `ChatModelUnitTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
