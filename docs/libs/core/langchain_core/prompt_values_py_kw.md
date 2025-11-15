# Keywords: libs/core/langchain_core/prompt_values.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompt_values.py`.

---

### Classs

#### `ChatPromptValue`

- **Type**: class
- **Description**: Chat prompt value.

A type of a prompt value that is built from messages.
- **Line**: 79
- **Reference**: [libs/core/langchain_core/prompt_values.py:79](../libs/core/langchain_core/prompt_values_docs.md)
- **Methods**: `to_string`, `to_messages`, `get_lc_namespace`

#### `ChatPromptValueConcrete`

- **Type**: class
- **Description**: Chat prompt value which explicitly lists out the message types it accepts.

For use in external schemas.
- **Line**: 137
- **Reference**: [libs/core/langchain_core/prompt_values.py:137](../libs/core/langchain_core/prompt_values_docs.md)
- **Methods**: 

#### `ImagePromptValue`

- **Type**: class
- **Description**: Image prompt value.
- **Line**: 121
- **Reference**: [libs/core/langchain_core/prompt_values.py:121](../libs/core/langchain_core/prompt_values_docs.md)
- **Methods**: `to_string`, `to_messages`

#### `ImageURL`

- **Type**: class
- **Description**: Image URL.
- **Line**: 106
- **Reference**: [libs/core/langchain_core/prompt_values.py:106](../libs/core/langchain_core/prompt_values_docs.md)
- **Methods**: 

#### `PromptValue`

- **Type**: class
- **Description**: Base abstract class for inputs to any language model.

`PromptValues` can be converted to both LLM (pure text-generation) inputs and
chat model inputs.
- **Line**: 24
- **Reference**: [libs/core/langchain_core/prompt_values.py:24](../libs/core/langchain_core/prompt_values_docs.md)
- **Methods**: `is_lc_serializable`, `get_lc_namespace`, `to_string`, `to_messages`

#### `StringPromptValue`

- **Type**: class
- **Description**: String prompt value.
- **Line**: 54
- **Reference**: [libs/core/langchain_core/prompt_values.py:54](../libs/core/langchain_core/prompt_values_docs.md)
- **Methods**: `get_lc_namespace`, `to_string`, `to_messages`

### Functions

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "chat"]`
- **Line**: 97
- **Reference**: [libs/core/langchain_core/prompt_values.py:97](../libs/core/langchain_core/prompt_values_docs.md)
- **Arguments**: `cls`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 32
- **Reference**: [libs/core/langchain_core/prompt_values.py:32](../libs/core/langchain_core/prompt_values_docs.md)
- **Arguments**: `cls`

#### `to_messages`

- **Type**: function
- **Description**: Return prompt (image URL) as messages.
- **Line**: 132
- **Reference**: [libs/core/langchain_core/prompt_values.py:132](../libs/core/langchain_core/prompt_values_docs.md)
- **Arguments**: `self`

#### `to_string`

- **Type**: function
- **Description**: Return prompt (image URL) as string.
- **Line**: 128
- **Reference**: [libs/core/langchain_core/prompt_values.py:128](../libs/core/langchain_core/prompt_values_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.load.serializable.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.serializable.Serializable

#### `langchain_core.messages.AnyMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AnyMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.TypedDict`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.TypedDict

### Identifiers

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Completion`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Image`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `PromptValues`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `Specifies`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `They`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `accepts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `auto`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `base64`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `built`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `converted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `detail`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `encoded`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `explicitly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py

#### `external`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompt_values.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
