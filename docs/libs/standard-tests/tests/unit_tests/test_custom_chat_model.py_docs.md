# File Documentation: libs/standard-tests/tests/unit_tests/test_custom_chat_model.py

## File Metadata

- **Path**: `libs/standard-tests/tests/unit_tests/test_custom_chat_model.py`
- **Filename**: `test_custom_chat_model.py`
- **Extension**: `.py`
- **Size**: 1,426 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/standard-tests/tests/unit_tests/test_custom_chat_model.py`.

## Original Source

```py
"""Test the standard tests on the custom chat model in the docs."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from langchain_tests.integration_tests import ChatModelIntegrationTests
from langchain_tests.unit_tests import ChatModelUnitTests

from .custom_chat_model import ChatParrotLink

if TYPE_CHECKING:
    from langchain_core.language_models.chat_models import BaseChatModel


class TestChatParrotLinkUnit(ChatModelUnitTests):
    @property
    def chat_model_class(self) -> type[ChatParrotLink]:
        return ChatParrotLink

    @property
    def chat_model_params(self) -> dict:
        return {"model": "bird-brain-001", "temperature": 0, "parrot_buffer_length": 50}


class TestChatParrotLinkIntegration(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> type[ChatParrotLink]:
        return ChatParrotLink

    @property
    def chat_model_params(self) -> dict:
        return {"model": "bird-brain-001", "temperature": 0, "parrot_buffer_length": 50}

    @pytest.mark.xfail(reason="ChatParrotLink doesn't implement bind_tools method")
    def test_unicode_tool_call_integration(
        self,
        model: BaseChatModel,
        tool_choice: str | None = None,  # noqa: PT028
        force_tool_call: bool = True,  # noqa: FBT001, FBT002, PT028
    ) -> None:
        """Expected failure as ChatParrotLink doesn't support tool calling yet."""

```

## High-Level Overview

**File**: `libs/standard-tests/tests/unit_tests/test_custom_chat_model.py`

This file contains 45 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `typing import TYPE_CHECKING`
- `pytest`
- `langchain_tests.integration_tests import ChatModelIntegrationTests`
- `langchain_tests.unit_tests import ChatModelUnitTests`
- `.custom_chat_model import ChatParrotLink`

#### Classes

This file defines the following classes:

- `TestChatParrotLinkUnit`
- `TestChatParrotLinkIntegration`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/standard-tests/tests/unit_tests/test_custom_chat_model.py](../../../../libs/standard-tests/tests/unit_tests/test_custom_chat_model.py)
- **Keyword Index**: [test_custom_chat_model.py_kw.md](./test_custom_chat_model.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

