# File Documentation: libs/cli/langchain_cli/integration_template/tests/integration_tests/test_chat_models.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_chat_models.py`
- **Filename**: `test_chat_models.py`
- **Extension**: `.py`
- **Size**: 650 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_chat_models.py`.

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

## High-Level Overview

**File**: `libs/cli/langchain_cli/integration_template/tests/integration_tests/test_chat_models.py`

This file contains 22 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Type`
- `__module_name__.chat_models import Chat__ModuleName__`
- `langchain_tests.integration_tests import ChatModelIntegrationTests`

#### Classes

This file defines the following classes:

- `TestChatParrotLinkIntegration`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/integration_template/tests/integration_tests/test_chat_models.py](../../../../../../libs/cli/langchain_cli/integration_template/tests/integration_tests/test_chat_models.py)
- **Keyword Index**: [test_chat_models.py_kw.md](./test_chat_models.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

