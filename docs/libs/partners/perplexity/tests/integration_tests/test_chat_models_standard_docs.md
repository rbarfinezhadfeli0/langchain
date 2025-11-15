# Documentation: test_chat_models_standard.py

## File Metadata

- **Path**: `libs/partners/perplexity/tests/integration_tests/test_chat_models_standard.py`
- **Type**: .py
- **Size**: 927 bytes
- **Lines**: 28

## Original Source

```py
"""Standard LangChain interface tests."""

import pytest
from langchain_core.language_models import BaseChatModel
from langchain_tests.integration_tests import ChatModelIntegrationTests

from langchain_perplexity import ChatPerplexity


class TestPerplexityStandard(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatPerplexity

    @property
    def chat_model_params(self) -> dict:
        return {"model": "sonar"}

    @pytest.mark.xfail(reason="TODO: handle in integration.")
    def test_double_messages_conversation(self, model: BaseChatModel) -> None:
        super().test_double_messages_conversation(model)

    @pytest.mark.xfail(reason="Raises 400: Custom stop words not supported.")
    def test_stop_sequence(self, model: BaseChatModel) -> None:
        super().test_stop_sequence(model)

    # TODO, API regressed for some reason after 2025-04-15

```

## Overview

This is a Python source file: `test_chat_models_standard.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Standard LangChain interface tests.

## Detailed Analysis

### Classes

#### `TestPerplexityStandard`
- Inherits from: `ChatModelIntegrationTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
