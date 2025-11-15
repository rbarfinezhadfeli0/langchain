# Keywords: libs/core/langchain_core/outputs/chat_generation.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/outputs/chat_generation.py`.

---

### Classs

#### `ChatGeneration`

- **Type**: class
- **Description**: A single chat generation output.

A subclass of `Generation` that represents the response from a chat model
that generates chat messages.

The `message` attribute is a structured representation of the
- **Line**: 17
- **Reference**: [libs/core/langchain_core/outputs/chat_generation.py:17](../libs/core/langchain_core/outputs/chat_generation_docs.md)
- **Methods**: `set_text`

#### `ChatGenerationChunk`

- **Type**: class
- **Description**: `ChatGeneration` chunk.

`ChatGeneration` chunks can be concatenated with other `ChatGeneration` chunks.
- **Line**: 74
- **Reference**: [libs/core/langchain_core/outputs/chat_generation.py:74](../libs/core/langchain_core/outputs/chat_generation_docs.md)
- **Methods**: `__add__`

### Functions

#### `__add__`

- **Type**: function
- **Description**: Concatenate two `ChatGenerationChunk`s.

Args:
    other: The other `ChatGenerationChunk` or list of `ChatGenerationChunk`
        to concatenate.

Raises:
    TypeError: If other is not a `ChatGenera
- **Line**: 86
- **Reference**: [libs/core/langchain_core/outputs/chat_generation.py:86](../libs/core/langchain_core/outputs/chat_generation_docs.md)
- **Arguments**: `self`, `other`

#### `merge_chat_generation_chunks`

- **Type**: function
- **Description**: Merge a list of `ChatGenerationChunk`s into a single `ChatGenerationChunk`.

Args:
    chunks: A list of `ChatGenerationChunk` to merge.

Returns:
    A merged `ChatGenerationChunk`, or None if the in
- **Line**: 126
- **Reference**: [libs/core/langchain_core/outputs/chat_generation.py:126](../libs/core/langchain_core/outputs/chat_generation_docs.md)
- **Arguments**: `chunks`

#### `set_text`

- **Type**: function
- **Description**: Set the text attribute to be the contents of the message.

Args:
    values: The values of the object.

Returns:
    The values of the object with the text attribute set.

Raises:
    ValueError: If t
- **Line**: 45
- **Reference**: [libs/core/langchain_core/outputs/chat_generation.py:45](../libs/core/langchain_core/outputs/chat_generation_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.BaseMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessageChunk

#### `langchain_core.outputs.generation.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.generation.Generation

#### `langchain_core.utils._merge.merge_dicts`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils._merge.merge_dicts

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Concatenate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `DIRECTLY`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Most`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `SHOULD`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Users`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `_merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `concatenate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `concatenated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/chat_generation.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
