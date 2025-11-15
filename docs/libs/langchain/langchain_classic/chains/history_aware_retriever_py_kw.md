# Keywords: libs/langchain/langchain_classic/chains/history_aware_retriever.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/history_aware_retriever.py`.

---

### Functions

#### `create_history_aware_retriever`

- **Type**: function
- **Description**: Create a chain that takes conversation history and returns documents.

If there is no `chat_history`, then the `input` is just passed directly to the
retriever. If there is `chat_history`, then the pr
- **Line**: 10
- **Reference**: [libs/langchain/langchain_classic/chains/history_aware_retriever.py:10](../libs/langchain/langchain_classic/chains/history_aware_retriever_docs.md)
- **Arguments**: `llm`, `retriever`, `prompt`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.language_models.LanguageModelLike`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelLike

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.retrievers.RetrieverLike`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.RetrieverLike

#### `langchain_core.retrievers.RetrieverOutputLike`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.RetrieverOutputLike

#### `langchain_core.runnables.RunnableBranch`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableBranch

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `LCEL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `LanguageModelLike`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `RetrieverLike`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `RetrieverOutputLike`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `RunnableBranch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `That`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `chat_history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `chat_retriever_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `community`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `directly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `form`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `generating`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `input_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `install`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `just`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `lambda`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/history_aware_retriever.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
