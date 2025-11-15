# Keywords: libs/langchain/langchain_classic/memory/chat_memory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/chat_memory.py`.

---

### Classs

#### `BaseChatMemory`

- **Type**: class
- **Description**: Abstract base class for chat memory.

**ATTENTION** This abstraction was created prior to when chat models had
    native tool calling capabilities.
    It does **NOT** support native tool calling cap
- **Line**: 25
- **Reference**: [libs/langchain/langchain_classic/memory/chat_memory.py:25](../libs/langchain/langchain_classic/memory/chat_memory_docs.md)
- **Methods**: `_get_input_output`, `save_context`, `clear`

### Functions

#### `_get_input_output`

- **Type**: function
- **Description**: Function: _get_input_output
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/memory/chat_memory.py:43](../libs/langchain/langchain_classic/memory/chat_memory_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

#### `clear`

- **Type**: function
- **Description**: Clear memory contents.
- **Line**: 98
- **Reference**: [libs/langchain/langchain_classic/memory/chat_memory.py:98](../libs/langchain/langchain_classic/memory/chat_memory_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer.
- **Line**: 74
- **Reference**: [libs/langchain/langchain_classic/memory/chat_memory.py:74](../libs/langchain/langchain_classic/memory/chat_memory_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

### Imports

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `langchain_classic.base_memory.BaseMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.base_memory.BaseMemory

#### `langchain_classic.memory.utils.get_prompt_input_key`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.utils.get_prompt_input_key

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.chat_history.BaseChatMessageHistory`

- **Type**: import
- **Description**: Imported module or function: langchain_core.chat_history.BaseChatMessageHistory

#### `langchain_core.chat_history.InMemoryChatMessageHistory`

- **Type**: import
- **Description**: Imported module or function: langchain_core.chat_history.InMemoryChatMessageHistory

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `warnings`

- **Type**: import
- **Description**: Imported module or function: warnings

### Identifiers

#### `ABSTRACTION`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `ATTENTION`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `BaseChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `CODE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `InMemoryChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `SILENTLY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `THIS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `aadd_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `abstraction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `aclear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `add_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `asave_context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `base_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `being`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `buffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `capabilities`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `chat_history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `created`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py

#### `desired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/chat_memory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
