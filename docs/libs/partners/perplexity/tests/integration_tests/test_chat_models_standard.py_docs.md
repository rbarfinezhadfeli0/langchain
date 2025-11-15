# File Documentation: libs/partners/perplexity/tests/integration_tests/test_chat_models_standard.py

## File Metadata

- **Path**: `libs/partners/perplexity/tests/integration_tests/test_chat_models_standard.py`
- **Filename**: `test_chat_models_standard.py`
- **Extension**: `.py`
- **Size**: 927 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/perplexity/tests/integration_tests/test_chat_models_standard.py`.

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

## High-Level Overview

**File**: `libs/partners/perplexity/tests/integration_tests/test_chat_models_standard.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.integration_tests import ChatModelIntegrationTests`
- `langchain_perplexity import ChatPerplexity`

#### Classes

This file defines the following classes:

- `TestPerplexityStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/perplexity/tests/integration_tests/test_chat_models_standard.py](../../../../../libs/partners/perplexity/tests/integration_tests/test_chat_models_standard.py)
- **Keyword Index**: [test_chat_models_standard.py_kw.md](./test_chat_models_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

