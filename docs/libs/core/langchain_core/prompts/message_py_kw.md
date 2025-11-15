# Keywords: libs/core/langchain_core/prompts/message.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/message.py`.

---

### Classs

#### `BaseMessagePromptTemplate`

- **Type**: class
- **Description**: Base class for message prompt templates.
- **Line**: 16
- **Reference**: [libs/core/langchain_core/prompts/message.py:16](../libs/core/langchain_core/prompts/message_docs.md)
- **Methods**: `is_lc_serializable`, `get_lc_namespace`, `format_messages`, `input_variables`, `pretty_repr`, `pretty_print`, `__add__`

### Functions

#### `__add__`

- **Type**: function
- **Description**: Combine two prompt templates.

Args:
    other: Another prompt template.

Returns:
    Combined prompt template.
- **Line**: 82
- **Reference**: [libs/core/langchain_core/prompts/message.py:82](../libs/core/langchain_core/prompts/message_docs.md)
- **Arguments**: `self`, `other`

#### `format_messages`

- **Type**: function
- **Description**: Format messages from kwargs. Should return a list of `BaseMessage` objects.

Args:
    **kwargs: Keyword arguments to use for formatting.

Returns:
    List of `BaseMessage` objects.
- **Line**: 34
- **Reference**: [libs/core/langchain_core/prompts/message.py:34](../libs/core/langchain_core/prompts/message_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "chat"]`
- **Line**: 25
- **Reference**: [libs/core/langchain_core/prompts/message.py:25](../libs/core/langchain_core/prompts/message_docs.md)
- **Arguments**: `cls`

#### `input_variables`

- **Type**: function
- **Description**: Input variables for this prompt template.

Returns:
    List of input variables.
- **Line**: 57
- **Reference**: [libs/core/langchain_core/prompts/message.py:57](../libs/core/langchain_core/prompts/message_docs.md)
- **Arguments**: `self`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 20
- **Reference**: [libs/core/langchain_core/prompts/message.py:20](../libs/core/langchain_core/prompts/message_docs.md)
- **Arguments**: `cls`

#### `pretty_print`

- **Type**: function
- **Description**: Print a human-readable representation.
- **Line**: 78
- **Reference**: [libs/core/langchain_core/prompts/message.py:78](../libs/core/langchain_core/prompts/message_docs.md)
- **Arguments**: `self`

#### `pretty_repr`

- **Type**: function
- **Description**: Human-readable representation.

Args:
    html: Whether to format as HTML.

Returns:
    Human-readable representation.
- **Line**: 64
- **Reference**: [libs/core/langchain_core/prompts/message.py:64](../libs/core/langchain_core/prompts/message_docs.md)
- **Arguments**: `self`, `html`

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

#### `langchain_core.load.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.Serializable

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.utils.interactive_env.is_interactive_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.interactive_env.is_interactive_env

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Combined`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `aformat_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `circular`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `formatting`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `html`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/message.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
