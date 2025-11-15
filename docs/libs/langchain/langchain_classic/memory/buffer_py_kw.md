# Keywords: libs/langchain/langchain_classic/memory/buffer.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/buffer.py`.

---

### Classs

#### `ConversationBufferMemory`

- **Type**: class
- **Description**: A basic memory implementation that simply stores the conversation history.

This stores the entire conversation history in memory without any
additional processing.

Note that additional processing ma
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:21](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Methods**: `buffer`, `_buffer_as_str`, `buffer_as_str`, `buffer_as_messages`, `memory_variables`, `load_memory_variables`

#### `ConversationStringBufferMemory`

- **Type**: class
- **Description**: A basic memory implementation that simply stores the conversation history.

This stores the entire conversation history in memory without any
additional processing.

Equivalent to ConversationBufferMe
- **Line**: 99
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:99](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Methods**: `validate_chains`, `memory_variables`, `load_memory_variables`, `save_context`, `clear`

### Functions

#### `_buffer_as_str`

- **Type**: function
- **Description**: Function: _buffer_as_str
- **Line**: 48
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:48](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`, `messages`

#### `buffer`

- **Type**: function
- **Description**: String buffer of memory.
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:36](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`

#### `buffer_as_messages`

- **Type**: function
- **Description**: Exposes the buffer as a list of messages in case return_messages is False.
- **Line**: 66
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:66](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`

#### `buffer_as_str`

- **Type**: function
- **Description**: Exposes the buffer as a string in case return_messages is True.
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:56](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`

#### `clear`

- **Type**: function
- **Description**: Clear memory contents.
- **Line**: 167
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:167](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history buffer.
- **Line**: 134
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:134](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: Will always return list of memory variables.
- **Line**: 129
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:129](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer.
- **Line**: 142
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:142](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

#### `validate_chains`

- **Type**: function
- **Description**: Validate that return messages is not True.
- **Line**: 121
- **Reference**: [libs/langchain/langchain_classic/memory/buffer.py:121](../libs/langchain/langchain_classic/memory/buffer_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `langchain_classic.base_memory.BaseMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.base_memory.BaseMemory

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `langchain_classic.memory.utils.get_prompt_input_key`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.utils.get_prompt_input_key

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `langchain_core.utils.pre_init`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pre_init

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Equivalent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Exposes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `abuffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `abuffer_as_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `abuffer_as_str`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `aclear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `aget_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `ai_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `aload_memory_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `asave_context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `base_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `conversations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py

#### `entire`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/buffer.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
