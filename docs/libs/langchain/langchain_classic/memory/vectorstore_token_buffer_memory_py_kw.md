# Keywords: libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py`.

---

### Classs

#### `ConversationVectorStoreTokenBufferMemory`

- **Type**: class
- **Description**: Conversation chat memory with token limit and vectordb backing.

load_memory_variables() will return a dict with the key "history".
It contains background information retrieved from the vector store
p
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py:37](../libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory_docs.md)
- **Methods**: `memory_retriever`, `load_memory_variables`, `save_context`, `save_remainder`, `_pop_and_store_interaction`, `_split_long_ai_text`

### Functions

#### `_pop_and_store_interaction`

- **Type**: function
- **Description**: Function: _pop_and_store_interaction
- **Line**: 168
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py:168](../libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory_docs.md)
- **Arguments**: `self`, `buffer`

#### `_split_long_ai_text`

- **Type**: function
- **Description**: Function: _split_long_ai_text
- **Line**: 181
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py:181](../libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory_docs.md)
- **Arguments**: `self`, `text`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history and memory buffer.
- **Line**: 123
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py:123](../libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_retriever`

- **Type**: function
- **Description**: Return a memory retriever from the passed retriever object.
- **Line**: 116
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py:116](../libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer. Pruned.
- **Line**: 145
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py:145](../libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

#### `save_remainder`

- **Type**: function
- **Description**: Save the remainder of the conversation buffer to the vector store.

Useful if you have made the VectorStore persistent, in which
case this can be called before the end of the session to store the
rema
- **Line**: 157
- **Reference**: [libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py:157](../libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory_docs.md)
- **Arguments**: `self`

### Imports

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `langchain_classic.memory.ConversationTokenBufferMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.ConversationTokenBufferMemory

#### `langchain_classic.memory.VectorStoreRetrieverMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.VectorStoreRetrieverMemory

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `langchain_classic.text_splitter.RecursiveCharacterTextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.text_splitter.RecursiveCharacterTextSplitter

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.prompts.chat.SystemMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.SystemMessagePromptTemplate

#### `langchain_core.vectorstores.VectorStoreRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStoreRetriever

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.PrivateAttr`

- **Type**: import
- **Description**: Imported module or function: pydantic.PrivateAttr

### Identifiers

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Chroma`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `ChromaDB`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `ConversationTokenBufferMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `HuggingFaceInstructEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Initialization`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Nice`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Potentially`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `PrivateAttr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Prune`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Pruned`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `RecursiveCharacterTextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Represent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `SystemMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Template`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Token`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `VectorStoreRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `VectorStoreRetrieverMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `Wednesdays`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `_memory_retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `_timestamps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `accepts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `ai_chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py

#### `as_retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/memory/vectorstore_token_buffer_memory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
