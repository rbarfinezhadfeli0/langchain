# Keywords: libs/langchain/langchain_classic/retrievers/re_phraser.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/re_phraser.py`.

---

### Classs

#### `RePhraseQueryRetriever`

- **Type**: class
- **Description**: Given a query, use an LLM to re-phrase it.

Then, retrieve docs for the re-phrased query.
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/retrievers/re_phraser.py:27](../libs/langchain/langchain_classic/retrievers/re_phraser_docs.md)
- **Methods**: `from_llm`, `_get_relevant_documents`

### Functions

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Get relevant documents given a user question.

Args:
    query: user question
    run_manager: callback handler to use

Returns:
    Relevant documents for re-phrased question
- **Line**: 61
- **Reference**: [libs/langchain/langchain_classic/retrievers/re_phraser.py:61](../libs/langchain/langchain_classic/retrievers/re_phraser_docs.md)
- **Arguments**: `self`, `query`

#### `from_llm`

- **Type**: function
- **Description**: Initialize from llm using default template.

The prompt used here expects a single input: `question`

Args:
    retriever: retriever to query documents from
    llm: llm for query generation using DEF
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/retrievers/re_phraser.py:37](../libs/langchain/langchain_classic/retrievers/re_phraser_docs.md)
- **Arguments**: `cls`, `retriever`, `llm`, `prompt`

### Imports

#### `langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun

#### `langchain_core.callbacks.CallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForRetrieverRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.language_models.BaseLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLLM

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Relevant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `Then`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `_aget_relevant_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `converting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `expects`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `from_template`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `generation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `get_child`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `info`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `information`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `language_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py

#### `llm_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/re_phraser.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
