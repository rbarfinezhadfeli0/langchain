# Keywords: libs/langchain/langchain_classic/memory/summary.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/summary.py`.

---

### Classs

#### `ConversationSummaryMemory`

- **Type**: class
- **Description**: Continually summarizes the conversation history.

The summary is updated after each conversation turn.
The implementations returns a summary of the conversation history which
can be used to provide co
- **Line**: 91
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:91](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Methods**: `from_messages`, `memory_variables`, `load_memory_variables`, `validate_prompt_input_variables`, `save_context`, `clear`

#### `SummarizerMixin`

- **Type**: class
- **Description**: Mixin for summarizer.
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:27](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Methods**: `predict_new_summary`

### Functions

#### `clear`

- **Type**: function
- **Description**: Clear memory contents.
- **Line**: 165
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:165](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Arguments**: `self`

#### `from_messages`

- **Type**: function
- **Description**: Create a ConversationSummaryMemory from a list of messages.

Args:
    llm: The language model to use for summarization.
    chat_memory: The chat history to summarize.
    summarize_step: Number of m
- **Line**: 103
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:103](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Arguments**: `cls`, `llm`, `chat_memory`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history buffer.
- **Line**: 136
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:136](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: Will always return list of memory variables.
- **Line**: 131
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:131](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Arguments**: `self`

#### `predict_new_summary`

- **Type**: function
- **Description**: Predict a new summary based on the messages and existing summary.

Args:
    messages: List of messages to summarize.
    existing_summary: Existing summary to build upon.

Returns:
    A new summary 
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:36](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Arguments**: `self`, `messages`, `existing_summary`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer.
- **Line**: 157
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:157](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

#### `validate_prompt_input_variables`

- **Type**: function
- **Description**: Validate that prompt input variables are consistent.
- **Line**: 145
- **Reference**: [libs/langchain/langchain_classic/memory/summary.py:145](../libs/langchain/langchain_classic/memory/summary_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `langchain_classic.memory.prompt.SUMMARY_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.prompt.SUMMARY_PROMPT

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.chat_history.BaseChatMessageHistory`

- **Type**: import
- **Description**: Imported module or function: langchain_core.chat_history.BaseChatMessageHistory

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.utils.pre_init`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pre_init

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `BaseChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Continually`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Existing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Mixin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Predict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Refer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `ai_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `apredict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `apredict_new_summary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `buffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `build`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `chat_history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/summary.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
