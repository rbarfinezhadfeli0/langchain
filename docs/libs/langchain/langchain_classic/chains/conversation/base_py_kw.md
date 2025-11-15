# Keywords: libs/langchain/langchain_classic/chains/conversation/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/conversation/base.py`.

---

### Classs

#### `ConversationChain`

- **Type**: class
- **Description**: Chain to have a conversation and load context from memory.

This class is deprecated in favor of `RunnableWithMessageHistory`. Please refer
to this tutorial for more detail: https://python.langchain.c
- **Line**: 19
- **Reference**: [libs/langchain/langchain_classic/chains/conversation/base.py:19](../libs/langchain/langchain_classic/chains/conversation/base_docs.md)
- **Methods**: `is_lc_serializable`, `input_keys`, `validate_prompt_input_variables`

### Functions

#### `input_keys`

- **Type**: function
- **Description**: Use this since so some prompt vars come from history.
- **Line**: 125
- **Reference**: [libs/langchain/langchain_classic/chains/conversation/base.py:125](../libs/langchain/langchain_classic/chains/conversation/base_docs.md)
- **Arguments**: `self`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Function: is_lc_serializable
- **Line**: 121
- **Reference**: [libs/langchain/langchain_classic/chains/conversation/base.py:121](../libs/langchain/langchain_classic/chains/conversation/base_docs.md)
- **Arguments**: `cls`

#### `validate_prompt_input_variables`

- **Type**: function
- **Description**: Validate that prompt input variables are consistent.
- **Line**: 130
- **Reference**: [libs/langchain/langchain_classic/chains/conversation/base.py:130](../libs/langchain/langchain_classic/chains/conversation/base_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_classic.base_memory.BaseMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.base_memory.BaseMemory

#### `langchain_classic.chains.conversation.prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.conversation.prompt.PROMPT

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.memory.buffer.ConversationBufferMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.buffer.ConversationBufferMemory

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `ConversationBufferMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `ConversationBufferWindowMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `InMemoryChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `More`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `RunnableWithMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Stream`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Support`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `ability`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `analogous`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `base_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `benefits`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `buffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `carries`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `chat_history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `chatbot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversation/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
