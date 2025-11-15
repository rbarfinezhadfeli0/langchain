# File Documentation: libs/partners/xai/tests/integration_tests/test_chat_models_standard.py

## File Metadata

- **Path**: `libs/partners/xai/tests/integration_tests/test_chat_models_standard.py`
- **Filename**: `test_chat_models_standard.py`
- **Extension**: `.py`
- **Size**: 1,718 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/xai/tests/integration_tests/test_chat_models_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest
from langchain_core.messages import AIMessage
from langchain_core.rate_limiters import InMemoryRateLimiter
from langchain_tests.integration_tests import (  # type: ignore[import-not-found]
    ChatModelIntegrationTests,  # type: ignore[import-not-found]
)
from typing_extensions import override

from langchain_xai import ChatXAI

if TYPE_CHECKING:
    from langchain_core.language_models import BaseChatModel

# Initialize the rate limiter in global scope, so it can be re-used across tests
rate_limiter = InMemoryRateLimiter(
    requests_per_second=0.5,
)

MODEL_NAME = "grok-4-fast-reasoning"


class TestXAIStandard(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatXAI

    @property
    def chat_model_params(self) -> dict:
        return {
            "model": MODEL_NAME,
            "rate_limiter": rate_limiter,
            "stream_usage": True,
        }

    @pytest.mark.xfail(
        reason="Default model does not support stop sequences, using grok-3 instead"
    )
    @override
    def test_stop_sequence(self, model: BaseChatModel) -> None:
        """Override to use `grok-3` which supports stop sequences."""
        params = {**self.chat_model_params, "model": "grok-3"}

        grok3_model = ChatXAI(**params)

        result = grok3_model.invoke("hi", stop=["you"])
        assert isinstance(result, AIMessage)

        custom_model = ChatXAI(
            **params,
            stop_sequences=["you"],
        )
        result = custom_model.invoke("hi")
        assert isinstance(result, AIMessage)

```

## High-Level Overview

**File**: `libs/partners/xai/tests/integration_tests/test_chat_models_standard.py`

This file contains 60 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `typing import TYPE_CHECKING`
- `pytest`
- `langchain_core.messages import AIMessage`
- `langchain_core.rate_limiters import InMemoryRateLimiter`
- `langchain_tests.integration_tests import (  # type: ignore[import-not-found]`
- `typing_extensions import override`
- `langchain_xai import ChatXAI`

#### Classes

This file defines the following classes:

- `TestXAIStandard`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/xai/tests/integration_tests/test_chat_models_standard.py](../../../../../libs/partners/xai/tests/integration_tests/test_chat_models_standard.py)
- **Keyword Index**: [test_chat_models_standard.py_kw.md](./test_chat_models_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

