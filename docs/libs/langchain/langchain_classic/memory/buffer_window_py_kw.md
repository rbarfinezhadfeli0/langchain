# Keywords: libs/langchain/langchain_classic/memory/buffer_window.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/buffer_window.py`.

---

### Classs

#### `ConversationBufferWindowMemory`

- **Type**: class
- **Description**: Use to keep track of the last k turns of a conversation.

If the number of messages in the conversation is more than the maximum number
of messages to keep, the oldest messages are dropped.
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/memory/buffer_window.py:18](../libs/langchain/langchain_classic/memory/buffer_window_docs.md)
- **Methods**: `buffer`, `buffer_as_str`, `buffer_as_messages`, `memory_variables`, `load_memory_variables`

### Functions

#### `buffer`

- **Type**: function
- **Description**: String buffer of memory.
- **Line**: 32
- **Reference**: [libs/langchain/langchain_classic/memory/buffer_window.py:32](../libs/langchain/langchain_classic/memory/buffer_window_docs.md)
- **Arguments**: `self`

#### `buffer_as_messages`

- **Type**: function
- **Description**: Exposes the buffer as a list of messages in case return_messages is True.
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/memory/buffer_window.py:47](../libs/langchain/langchain_classic/memory/buffer_window_docs.md)
- **Arguments**: `self`

#### `buffer_as_str`

- **Type**: function
- **Description**: Exposes the buffer as a string in case return_messages is False.
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/memory/buffer_window.py:37](../libs/langchain/langchain_classic/memory/buffer_window_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history buffer.
- **Line**: 57
- **Reference**: [libs/langchain/langchain_classic/memory/buffer_window.py:57](../libs/langchain/langchain_classic/memory/buffer_window_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: Will always return list of memory variables.
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/memory/buffer_window.py:52](../libs/langchain/langchain_classic/memory/buffer_window_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `Exposes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `ai_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `dropped`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `get_buffer_string`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `guide`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `https`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `human_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `keep`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `last`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `memory_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `migrating_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `migration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `more`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `oldest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py

#### `python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer_window.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
