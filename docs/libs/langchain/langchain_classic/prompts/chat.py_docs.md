# File Documentation: libs/langchain/langchain_classic/prompts/chat.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/prompts/chat.py`
- **Filename**: `chat.py`
- **Extension**: `.py`
- **Size**: 1,084 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/prompts/chat.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/prompts/chat.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompt_values import ChatPromptValue, ChatPromptValueConcrete`
- `langchain_core.prompts.chat import (`
- `langchain_core.prompts.message import BaseMessagePromptTemplate`

## Related Files

- **Source**: [libs/langchain/langchain_classic/prompts/chat.py](../../../../libs/langchain/langchain_classic/prompts/chat.py)
- **Keyword Index**: [chat.py_kw.md](./chat.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

