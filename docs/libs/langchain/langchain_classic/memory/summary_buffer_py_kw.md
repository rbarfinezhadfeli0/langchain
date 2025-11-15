# Keywords: libs/langchain/langchain_classic/memory/summary_buffer.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/summary_buffer.py`.

---

### Classs

#### `ConversationSummaryBufferMemory`

- **Type**: class
- **Description**: Buffer with summarizer for storing conversation memory.

Provides a running summary of the conversation together with the most recent
messages in the conversation under the constraint that the total n
- **Line**: 20
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:20](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Methods**: `buffer`, `memory_variables`, `load_memory_variables`, `validate_prompt_input_variables`, `save_context`, `prune`, `clear`

### Functions

#### `buffer`

- **Type**: function
- **Description**: String buffer of memory.
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:33](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Arguments**: `self`

#### `clear`

- **Type**: function
- **Description**: Clear memory contents.
- **Line**: 140
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:140](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history buffer.
- **Line**: 48
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:48](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: Will always return list of memory variables.
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:43](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Arguments**: `self`

#### `prune`

- **Type**: function
- **Description**: Prune buffer if it exceeds max token limit.
- **Line**: 112
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:112](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer.
- **Line**: 98
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:98](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

#### `validate_prompt_input_variables`

- **Type**: function
- **Description**: Validate that prompt input variables are consistent.
- **Line**: 86
- **Reference**: [libs/langchain/langchain_classic/memory/summary_buffer.py:86](../libs/langchain/langchain_classic/memory/summary_buffer_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `langchain_classic.memory.summary.SummarizerMixin`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.summary.SummarizerMixin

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

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Buffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Provides`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Prune`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `SummarizerMixin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `abuffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `aclear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `aget_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `ai_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `aload_memory_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `apredict_new_summary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `aprune`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `asave_context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `certain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `constraint`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `curr_buffer_length`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `exceed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `exceeds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `expected_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py

#### `expects`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary_buffer.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
