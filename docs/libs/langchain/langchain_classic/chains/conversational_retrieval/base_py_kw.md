# Keywords: libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/conversational_retrieval/base.py`.

---

### Classs

#### `BaseConversationalRetrievalChain`

- **Type**: class
- **Description**: Chain for chatting with an index.
- **Line**: 77
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:77](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Methods**: `input_keys`, `get_input_schema`, `output_keys`, `_get_docs`, `_call`, `save`

#### `ChatVectorDBChain`

- **Type**: class
- **Description**: Chain for chatting with a vector database.
- **Line**: 498
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:498](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Methods**: `_chain_type`, `_raise_deprecation`, `_get_docs`, `from_llm`

#### `ConversationalRetrievalChain`

- **Type**: class
- **Description**: Chain for having a conversation based on retrieved documents.

This class is deprecated. See below for an example implementation using
`create_retrieval_chain`. Additional walkthroughs can be found at
- **Line**: 263
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:263](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Methods**: `_reduce_tokens_below_limit`, `_get_docs`, `from_llm`

#### `InputType`

- **Type**: class
- **Description**: Input type for ConversationalRetrievalChain.
- **Line**: 68
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:68](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Methods**: 

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 143
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:143](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 506
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:506](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `self`

#### `_get_chat_history`

- **Type**: function
- **Description**: Function: _get_chat_history
- **Line**: 45
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:45](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `chat_history`

#### `_get_docs`

- **Type**: function
- **Description**: Get docs.
- **Line**: 521
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:521](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `self`, `question`, `inputs`

#### `_raise_deprecation`

- **Type**: function
- **Description**: Function: _raise_deprecation
- **Line**: 511
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:511](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `cls`, `values`

#### `_reduce_tokens_below_limit`

- **Type**: function
- **Description**: Function: _reduce_tokens_below_limit
- **Line**: 389
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:389](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `self`, `docs`

#### `from_llm`

- **Type**: function
- **Description**: Load chain from LLM.
- **Line**: 549
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:549](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `cls`, `llm`, `vectorstore`, `condense_question_prompt`, `chain_type`, `combine_docs_chain_kwargs`, `callbacks`

#### `get_input_schema`

- **Type**: function
- **Description**: Function: get_input_schema
- **Line**: 117
- **Reference**: [libs/langchain/langchain_classic/chains/conversational_retrieval/base.py:117](../libs/langchain/langchain_classic/chains/conversational_retrieval/base_docs.md)
- **Arguments**: `self`, `config`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Contextualize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Depending`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Follow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `History`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/conversational_retrieval/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
