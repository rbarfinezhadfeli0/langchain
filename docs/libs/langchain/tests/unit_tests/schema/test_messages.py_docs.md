# File Documentation: libs/langchain/tests/unit_tests/schema/test_messages.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_messages.py`
- **Filename**: `test_messages.py`
- **Extension**: `.py`
- **Size**: 651 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/test_messages.py`.

## Original Source

```py
from langchain_classic.schema.messages import __all__

EXPECTED_ALL = [
    "AIMessage",
    "AIMessageChunk",
    "BaseMessage",
    "BaseMessageChunk",
    "ChatMessage",
    "ChatMessageChunk",
    "FunctionMessage",
    "FunctionMessageChunk",
    "HumanMessage",
    "HumanMessageChunk",
    "SystemMessage",
    "SystemMessageChunk",
    "ToolMessage",
    "ToolMessageChunk",
    "_message_from_dict",
    "_message_to_dict",
    "message_to_dict",
    "get_buffer_string",
    "merge_content",
    "messages_from_dict",
    "messages_to_dict",
    "AnyMessage",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/test_messages.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.messages import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/test_messages.py](../../../../../libs/langchain/tests/unit_tests/schema/test_messages.py)
- **Keyword Index**: [test_messages.py_kw.md](./test_messages.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

