# Documentation: fake_chat_model.py

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/fake_chat_model.py`
- **Type**: .py
- **Size**: 1381 bytes
- **Lines**: 46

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

## Overview

This is a Python source file: `fake_chat_model.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Fake Chat Model wrapper for testing purposes.

## Detailed Analysis

### Classes

#### `FakeEchoPromptChatModel`
- Inherits from: `SimpleChatModel`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_fake_chat_model.py` or `libs_partners_prompty_tests_unit_tests_fake_chat_model_test.py`
