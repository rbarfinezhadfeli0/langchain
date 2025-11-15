# Keywords: libs/core/langchain_core/retrievers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/retrievers.py`.

---

### Classs

#### `BaseRetriever`

- **Type**: class
- **Description**: Abstract base class for a document retrieval system.

A retrieval system is defined as something that can take string queries and return
the most 'relevant' documents from some source.

Usage:

A retr
- **Line**: 52
- **Reference**: [libs/core/langchain_core/retrievers.py:52](../libs/core/langchain_core/retrievers_docs.md)
- **Methods**: `__init_subclass__`, `_get_ls_params`, `invoke`, `_get_relevant_documents`

#### `LangSmithRetrieverParams`

- **Type**: class
- **Description**: LangSmith parameters for tracing.
- **Line**: 39
- **Reference**: [libs/core/langchain_core/retrievers.py:39](../libs/core/langchain_core/retrievers_docs.md)
- **Methods**: 

### Functions

#### `__init_subclass__`

- **Type**: function
- **Description**: Function: __init_subclass__
- **Line**: 140
- **Reference**: [libs/core/langchain_core/retrievers.py:140](../libs/core/langchain_core/retrievers_docs.md)
- **Arguments**: `cls`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 161
- **Reference**: [libs/core/langchain_core/retrievers.py:161](../libs/core/langchain_core/retrievers_docs.md)
- **Arguments**: `self`

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Get documents relevant to a query.

Args:
    query: String to find relevant documents for.
    run_manager: The callback handler to use.

Returns:
    List of relevant documents.
- **Line**: 292
- **Reference**: [libs/core/langchain_core/retrievers.py:292](../libs/core/langchain_core/retrievers_docs.md)
- **Arguments**: `self`, `query`

#### `invoke`

- **Type**: function
- **Description**: Invoke the retriever to get relevant documents.

Main entry point for synchronous retriever invocations.

Args:
    input: The query string.
    config: Configuration for the retriever.
    **kwargs: 
- **Line**: 173
- **Reference**: [libs/core/langchain_core/retrievers.py:173](../libs/core/langchain_core/retrievers_docs.md)
- **Arguments**: `self`, `input`, `config`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `inspect.signature`

- **Type**: import
- **Description**: Imported module or function: inspect.signature

#### `langchain_core.callbacks.manager.AsyncCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManager

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForRetrieverRun

#### `langchain_core.callbacks.manager.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManager

#### `langchain_core.callbacks.manager.CallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForRetrieverRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `langchain_core.runnables.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableSerializable

#### `langchain_core.runnables.config.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.run_in_executor

#### `langchain_core.runnables.ensure_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.ensure_config

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Cosine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Main`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Optionally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `RetrieverInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `RetrieverLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `RetrieverOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `RetrieverOutputLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Simple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `SimpleRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `TFIDFRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Usage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `Vector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/retrievers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
