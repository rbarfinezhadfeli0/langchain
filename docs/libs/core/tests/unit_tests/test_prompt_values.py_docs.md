# File Documentation: libs/core/tests/unit_tests/test_prompt_values.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/test_prompt_values.py`
- **Filename**: `test_prompt_values.py`
- **Extension**: `.py`
- **Size**: 734 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/test_prompt_values.py`.

## Original Source

```py
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    HumanMessage,
    HumanMessageChunk,
    SystemMessage,
    SystemMessageChunk,
    ToolMessage,
    ToolMessageChunk,
)
from langchain_core.prompt_values import ChatPromptValueConcrete


def test_chat_prompt_value_concrete() -> None:
    messages: list = [
        AIMessage("foo"),
        HumanMessage("foo"),
        SystemMessage("foo"),
        ToolMessage("foo", tool_call_id="foo"),
        AIMessageChunk(content="foo"),
        HumanMessageChunk(content="foo"),
        SystemMessageChunk(content="foo"),
        ToolMessageChunk(content="foo", tool_call_id="foo"),
    ]
    assert ChatPromptValueConcrete(messages=messages).messages == messages

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/test_prompt_values.py`

This file contains 26 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.messages import (`
- `langchain_core.prompt_values import ChatPromptValueConcrete`

#### Functions

This file defines the following functions:

- `test_chat_prompt_value_concrete()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/test_prompt_values.py](../../../../libs/core/tests/unit_tests/test_prompt_values.py)
- **Keyword Index**: [test_prompt_values.py_kw.md](./test_prompt_values.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

