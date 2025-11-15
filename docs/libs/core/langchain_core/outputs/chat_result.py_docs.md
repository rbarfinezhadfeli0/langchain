# File Documentation: libs/core/langchain_core/outputs/chat_result.py

## File Metadata

- **Path**: `libs/core/langchain_core/outputs/chat_result.py`
- **Filename**: `chat_result.py`
- **Extension**: `.py`
- **Size**: 1,324 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/outputs/chat_result.py`.

## Original Source

```py
"""Chat result schema."""

from pydantic import BaseModel

from langchain_core.outputs.chat_generation import ChatGeneration


class ChatResult(BaseModel):
    """Use to represent the result of a chat model call with a single prompt.

    This container is used internally by some implementations of chat model,
    it will eventually be mapped to a more general `LLMResult` object, and
    then projected into an `AIMessage` object.

    LangChain users working with chat models will usually access information via
    `AIMessage` (returned from runnable interfaces) or `LLMResult` (available
    via callbacks). Please refer the `AIMessage` and `LLMResult` schema documentation
    for more information.
    """

    generations: list[ChatGeneration]
    """List of the chat generations.

    Generations is a list to allow for multiple candidate generations for a single
    input prompt.
    """
    llm_output: dict | None = None
    """For arbitrary LLM provider specific output.

    This dictionary is a free-form dictionary that can contain any information that the
    provider wants to return. It is not standardized and is provider-specific.

    Users should generally avoid relying on this field and instead rely on
    accessing relevant information from standardized fields present in
    AIMessage.
    """

```

## High-Level Overview

**File**: `libs/core/langchain_core/outputs/chat_result.py`

This file contains 37 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pydantic import BaseModel`
- `langchain_core.outputs.chat_generation import ChatGeneration`

#### Classes

This file defines the following classes:

- `ChatResult`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/outputs/chat_result.py](../../../../libs/core/langchain_core/outputs/chat_result.py)
- **Keyword Index**: [chat_result.py_kw.md](./chat_result.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

