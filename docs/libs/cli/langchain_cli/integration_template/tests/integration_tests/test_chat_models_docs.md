# Documentation: test_chat_models.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_chat_models.py`
- **Type**: .py
- **Size**: 650 bytes
- **Lines**: 22

## Original Source

```py
"""Test Chat__ModuleName__ chat model."""

from typing import Type

from __module_name__.chat_models import Chat__ModuleName__
from langchain_tests.integration_tests import ChatModelIntegrationTests


class TestChatParrotLinkIntegration(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> Type[Chat__ModuleName__]:
        return Chat__ModuleName__

    @property
    def chat_model_params(self) -> dict:
        # These should be parameters used to initialize your integration for testing
        return {
            "model": "bird-brain-001",
            "temperature": 0,
            "parrot_buffer_length": 50,
        }

```

## Overview

This is a Python source file: `test_chat_models.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test Chat__ModuleName__ chat model.

## Detailed Analysis

### Classes

#### `TestChatParrotLinkIntegration`
- Inherits from: `ChatModelIntegrationTests`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
