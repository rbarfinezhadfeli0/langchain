# File Documentation: libs/langchain/langchain_classic/schema/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/schema/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 2,075 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/schema/__init__.py`.

## Original Source

```py
"""**Schemas** are the LangChain Base Classes and Interfaces."""

from langchain_core.agents import AgentAction, AgentFinish
from langchain_core.caches import BaseCache
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.documents import BaseDocumentTransformer, Document
from langchain_core.exceptions import LangChainException, OutputParserException
from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    ChatMessage,
    FunctionMessage,
    HumanMessage,
    SystemMessage,
    _message_from_dict,
    get_buffer_string,
    messages_from_dict,
    messages_to_dict,
)
from langchain_core.messages.base import message_to_dict
from langchain_core.output_parsers import (
    BaseLLMOutputParser,
    BaseOutputParser,
    StrOutputParser,
)
from langchain_core.outputs import (
    ChatGeneration,
    ChatResult,
    Generation,
    LLMResult,
    RunInfo,
)
from langchain_core.prompt_values import PromptValue
from langchain_core.prompts import BasePromptTemplate, format_document
from langchain_core.retrievers import BaseRetriever
from langchain_core.stores import BaseStore

from langchain_classic.base_memory import BaseMemory

RUN_KEY = "__run"

# Backwards compatibility.
Memory = BaseMemory
_message_to_dict = message_to_dict

__all__ = [
    "RUN_KEY",
    "AIMessage",
    "AgentAction",
    "AgentFinish",
    "BaseCache",
    "BaseChatMessageHistory",
    "BaseDocumentTransformer",
    "BaseLLMOutputParser",
    "BaseMemory",
    "BaseMessage",
    "BaseOutputParser",
    "BasePromptTemplate",
    "BaseRetriever",
    "BaseStore",
    "ChatGeneration",
    "ChatMessage",
    "ChatResult",
    "Document",
    "FunctionMessage",
    "Generation",
    "HumanMessage",
    "LLMResult",
    "LangChainException",
    "Memory",
    "OutputParserException",
    "PromptValue",
    "RunInfo",
    "StrOutputParser",
    "SystemMessage",
    "_message_from_dict",
    "_message_to_dict",
    "format_document",
    "get_buffer_string",
    "message_to_dict",
    "messages_from_dict",
    "messages_to_dict",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/schema/__init__.py`

This file contains 84 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction, AgentFinish`
- `langchain_core.caches import BaseCache`
- `langchain_core.chat_history import BaseChatMessageHistory`
- `langchain_core.documents import BaseDocumentTransformer, Document`
- `langchain_core.exceptions import LangChainException, OutputParserException`
- `langchain_core.messages import (`
- `langchain_core.messages.base import message_to_dict`
- `langchain_core.output_parsers import (`
- `langchain_core.outputs import (`
- `langchain_core.prompt_values import PromptValue`
- `langchain_core.prompts import BasePromptTemplate, format_document`
- `langchain_core.retrievers import BaseRetriever`
- `langchain_core.stores import BaseStore`
- `langchain_classic.base_memory import BaseMemory`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/schema/__init__.py](../../../../libs/langchain/langchain_classic/schema/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

