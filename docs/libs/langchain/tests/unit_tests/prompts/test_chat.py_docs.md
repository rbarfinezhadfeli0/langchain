# File Documentation: libs/langchain/tests/unit_tests/prompts/test_chat.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/prompts/test_chat.py`
- **Filename**: `test_chat.py`
- **Extension**: `.py`
- **Size**: 643 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/prompts/test_chat.py`.

## Original Source

```py
from langchain_classic.prompts.chat import __all__

EXPECTED_ALL = [
    "MessageLike",
    "MessageLikeRepresentation",
    "MessagePromptTemplateT",
    "AIMessagePromptTemplate",
    "BaseChatPromptTemplate",
    "BaseMessagePromptTemplate",
    "BaseStringMessagePromptTemplate",
    "ChatMessagePromptTemplate",
    "ChatPromptTemplate",
    "ChatPromptValue",
    "ChatPromptValueConcrete",
    "HumanMessagePromptTemplate",
    "MessagesPlaceholder",
    "SystemMessagePromptTemplate",
    "_convert_to_message",
    "_create_template_from_message_type",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/prompts/test_chat.py`

This file contains 25 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.prompts.chat import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/prompts/test_chat.py](../../../../../libs/langchain/tests/unit_tests/prompts/test_chat.py)
- **Keyword Index**: [test_chat.py_kw.md](./test_chat.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

