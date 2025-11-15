# File Documentation: libs/partners/prompty/tests/unit_tests/fake_chat_model.py

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/fake_chat_model.py`
- **Filename**: `fake_chat_model.py`
- **Extension**: `.py`
- **Size**: 1,381 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/prompty/tests/unit_tests/fake_chat_model.py`.

## Original Source

```py
"""Fake Chat Model wrapper for testing purposes."""

import json
from typing import Any

from langchain_core.callbacks import (
    AsyncCallbackManagerForLLMRun,
    CallbackManagerForLLMRun,
)
from langchain_core.language_models.chat_models import SimpleChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult


class FakeEchoPromptChatModel(SimpleChatModel):
    """Fake Chat Model wrapper for testing purposes."""

    def _call(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> str:
        return json.dumps([message.model_dump() for message in messages])

    async def _agenerate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: AsyncCallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> ChatResult:
        output_str = "fake response 2"
        message = AIMessage(content=output_str)
        generation = ChatGeneration(message=message)
        return ChatResult(generations=[generation])

    @property
    def _llm_type(self) -> str:
        return "fake-echo-prompt-chat-model"

    @property
    def _identifying_params(self) -> dict[str, Any]:
        return {"key": "fake"}

```

## High-Level Overview

**File**: `libs/partners/prompty/tests/unit_tests/fake_chat_model.py`

This file contains 46 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `json`
- `typing import Any`
- `langchain_core.callbacks import (`
- `langchain_core.language_models.chat_models import SimpleChatModel`
- `langchain_core.messages import AIMessage, BaseMessage`
- `langchain_core.outputs import ChatGeneration, ChatResult`

#### Classes

This file defines the following classes:

- `FakeEchoPromptChatModel`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/prompty/tests/unit_tests/fake_chat_model.py](../../../../../libs/partners/prompty/tests/unit_tests/fake_chat_model.py)
- **Keyword Index**: [fake_chat_model.py_kw.md](./fake_chat_model.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

