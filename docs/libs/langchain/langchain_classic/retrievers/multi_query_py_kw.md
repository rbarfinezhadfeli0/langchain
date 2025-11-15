# Keywords: libs/langchain/langchain_classic/retrievers/multi_query.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/multi_query.py`.

---

### Classs

#### `LineListOutputParser`

- **Type**: class
- **Description**: Output parser for a list of lines.
- **Line**: 23
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:23](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Methods**: `parse`

#### `MultiQueryRetriever`

- **Type**: class
- **Description**: Given a query, use an LLM to write a set of queries.

Retrieve docs for each query. Return the unique union of all retrieved docs.
- **Line**: 49
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:49](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Methods**: `from_llm`, `_get_relevant_documents`, `generate_queries`, `retrieve_documents`, `unique_union`

### Functions

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Get relevant documents given a user query.

Args:
    query: user query
    run_manager: the callback handler to use.

Returns:
    Unique union of relevant documents from all generated queries
- **Line**: 164
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:164](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Arguments**: `self`, `query`

#### `_unique_documents`

- **Type**: function
- **Description**: Function: _unique_documents
- **Line**: 45
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:45](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Arguments**: `documents`

#### `from_llm`

- **Type**: function
- **Description**: Initialize from llm using default template.

Args:
    retriever: retriever to query documents from
    llm: llm for query generation using DEFAULT_QUERY_PROMPT
    prompt: The prompt which aims to ge
- **Line**: 64
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:64](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Arguments**: `cls`, `retriever`, `llm`, `prompt`, `parser_key`, `include_original`

#### `generate_queries`

- **Type**: function
- **Description**: Generate queries based upon user input.

Args:
    question: user query
    run_manager: run manager for callbacks

Returns:
    List of LLM generated queries that are similar to the user input
- **Line**: 185
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:185](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Arguments**: `self`, `question`, `run_manager`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:27](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Arguments**: `self`, `text`

#### `retrieve_documents`

- **Type**: function
- **Description**: Run all LLM generated queries.

Args:
    queries: query list
    run_manager: run manager for callbacks

Returns:
    List of retrieved Documents
- **Line**: 208
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:208](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Arguments**: `self`, `queries`, `run_manager`

#### `unique_union`

- **Type**: function
- **Description**: Get unique Documents.

Args:
    documents: List of retrieved Documents

Returns:
    List of unique retrieved Documents
- **Line**: 231
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_query.py:231](../libs/langchain/langchain_classic/retrievers/multi_query_docs.md)
- **Arguments**: `self`, `documents`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun

#### `langchain_core.callbacks.CallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForRetrieverRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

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

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `ARG003`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `DEPRECATED`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Generated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Original`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Provide`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Retrieve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Unique`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `Your`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `_aget_relevant_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `agenerate_queries`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `aims`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `aretrieve_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_query.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
