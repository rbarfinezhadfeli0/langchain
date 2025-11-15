# Keywords: libs/langchain/langchain_classic/memory/token_buffer.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/token_buffer.py`.

---

### Classs

#### `ConversationTokenBufferMemory`

- **Type**: class
- **Description**: Conversation chat memory with token limit.

Keeps only the most recent messages in the conversation under the constraint
that the total number of tokens in the conversation does not exceed a certain l
- **Line**: 19
- **Reference**: [libs/langchain/langchain_classic/memory/token_buffer.py:19](../libs/langchain/langchain_classic/memory/token_buffer_docs.md)
- **Methods**: `buffer`, `buffer_as_str`, `buffer_as_messages`, `memory_variables`, `load_memory_variables`, `save_context`

### Functions

#### `buffer`

- **Type**: function
- **Description**: String buffer of memory.
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/memory/token_buffer.py:33](../libs/langchain/langchain_classic/memory/token_buffer_docs.md)
- **Arguments**: `self`

#### `buffer_as_messages`

- **Type**: function
- **Description**: Exposes the buffer as a list of messages in case return_messages is True.
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/memory/token_buffer.py:47](../libs/langchain/langchain_classic/memory/token_buffer_docs.md)
- **Arguments**: `self`

#### `buffer_as_str`

- **Type**: function
- **Description**: Exposes the buffer as a string in case return_messages is False.
- **Line**: 38
- **Reference**: [libs/langchain/langchain_classic/memory/token_buffer.py:38](../libs/langchain/langchain_classic/memory/token_buffer_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history buffer.
- **Line**: 57
- **Reference**: [libs/langchain/langchain_classic/memory/token_buffer.py:57](../libs/langchain/langchain_classic/memory/token_buffer_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: Will always return list of memory variables.
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/memory/token_buffer.py:52](../libs/langchain/langchain_classic/memory/token_buffer_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer. Pruned.
- **Line**: 61
- **Reference**: [libs/langchain/langchain_classic/memory/token_buffer.py:61](../libs/langchain/langchain_classic/memory/token_buffer_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

### Imports

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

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
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Exposes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Keeps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Prune`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Pruned`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `ai_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `certain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `constraint`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `curr_buffer_length`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `exceed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `exceeds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `get_buffer_string`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `get_num_tokens_from_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `guide`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `https`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `human_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py

#### `language_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/token_buffer.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
