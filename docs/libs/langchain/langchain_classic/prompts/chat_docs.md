# Documentation: chat.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/prompts/chat.py`
- **Type**: .py
- **Size**: 1084 bytes
- **Lines**: 38

## Original Source

```py
from langchain_core.prompt_values import ChatPromptValue, ChatPromptValueConcrete
from langchain_core.prompts.chat import (
    AIMessagePromptTemplate,
    BaseChatPromptTemplate,
    BaseStringMessagePromptTemplate,
    ChatMessagePromptTemplate,
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessageLike,
    MessageLikeRepresentation,
    MessagePromptTemplateT,
    MessagesPlaceholder,
    SystemMessagePromptTemplate,
    _convert_to_message,
    _create_template_from_message_type,
)

__all__ = [
    "AIMessagePromptTemplate",
    "BaseChatPromptTemplate",
    "BaseMessagePromptTemplate",
    "BaseStringMessagePromptTemplate",
    "ChatMessagePromptTemplate",
    "ChatPromptTemplate",
    "ChatPromptValue",
    "ChatPromptValueConcrete",
    "HumanMessagePromptTemplate",
    "MessageLike",
    "MessageLikeRepresentation",
    "MessagePromptTemplateT",
    "MessagesPlaceholder",
    "SystemMessagePromptTemplate",
    "_convert_to_message",
    "_create_template_from_message_type",
]

from langchain_core.prompts.message import BaseMessagePromptTemplate

```

## Overview

This is a Python source file: `chat.py`

- Imports external modules

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_chat.py` or `libs_langchain_langchain_classic_prompts_chat_test.py`
