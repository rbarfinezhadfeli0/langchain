# Keywords: libs/core/langchain_core/chat_history.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/chat_history.py`.

---

### Classs

#### `BaseChatMessageHistory`

- **Type**: class
- **Description**: Abstract base class for storing chat message history.

Implementations guidelines:

Implementations are expected to over-ride all or some of the following methods:

* add_messages: sync variant for bu
- **Line**: 22
- **Reference**: [libs/core/langchain_core/chat_history.py:22](../libs/core/langchain_core/chat_history_docs.md)
- **Methods**: `add_user_message`, `add_ai_message`, `add_message`, `add_messages`, `clear`, `__str__`

#### `InMemoryChatMessageHistory`

- **Type**: class
- **Description**: In memory implementation of chat message history.

Stores messages in a memory list.
- **Line**: 202
- **Reference**: [libs/core/langchain_core/chat_history.py:202](../libs/core/langchain_core/chat_history_docs.md)
- **Methods**: `add_message`, `clear`

### Functions

#### `__str__`

- **Type**: function
- **Description**: Return a string representation of the chat history.
- **Line**: 197
- **Reference**: [libs/core/langchain_core/chat_history.py:197](../libs/core/langchain_core/chat_history_docs.md)
- **Arguments**: `self`

#### `add_ai_message`

- **Type**: function
- **Description**: Convenience method for adding an `AIMessage` string to the store.

!!! note
    This is a convenience method. Code should favor the bulk `add_messages`
    interface instead to save on round-trips to 
- **Line**: 131
- **Reference**: [libs/core/langchain_core/chat_history.py:131](../libs/core/langchain_core/chat_history_docs.md)
- **Arguments**: `self`, `message`

#### `add_message`

- **Type**: function
- **Description**: Add a self-created message to the store.

Args:
    message: The message to add.
- **Line**: 223
- **Reference**: [libs/core/langchain_core/chat_history.py:223](../libs/core/langchain_core/chat_history_docs.md)
- **Arguments**: `self`, `message`

#### `add_messages`

- **Type**: function
- **Description**: Add a list of messages.

Implementations should over-ride this method to handle bulk addition of messages
in an efficient manner to avoid unnecessary round-trips to the underlying store.

Args:
    me
- **Line**: 169
- **Reference**: [libs/core/langchain_core/chat_history.py:169](../libs/core/langchain_core/chat_history_docs.md)
- **Arguments**: `self`, `messages`

#### `add_user_message`

- **Type**: function
- **Description**: Convenience method for adding a human message string to the store.

!!! note
    This is a convenience method. Code should favor the bulk `add_messages`
    interface instead to save on round-trips to
- **Line**: 114
- **Reference**: [libs/core/langchain_core/chat_history.py:114](../libs/core/langchain_core/chat_history_docs.md)
- **Arguments**: `self`, `message`

#### `clear`

- **Type**: function
- **Description**: Clear all messages from the store.
- **Line**: 239
- **Reference**: [libs/core/langchain_core/chat_history.py:239](../libs/core/langchain_core/chat_history_docs.md)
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

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `langchain_core.runnables.config.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.run_in_executor

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Existing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `FileChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `FileNotFoundError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Implementations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Implementers`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Shows`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Stores`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `Usage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `aadd_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `aclear`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `adding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `aget_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `all_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/chat_history.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
