# Keywords: libs/langchain/langchain_classic/retrievers/multi_vector.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/multi_vector.py`.

---

### Classs

#### `MultiVectorRetriever`

- **Type**: class
- **Description**: Retrieve from a set of multiple embeddings for the same document.
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_vector.py:29](../libs/langchain/langchain_classic/retrievers/multi_vector_docs.md)
- **Methods**: `_shim_docstore`, `_get_relevant_documents`

#### `SearchType`

- **Type**: class
- **Description**: Enumerator of the types of search to perform.
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_vector.py:18](../libs/langchain/langchain_classic/retrievers/multi_vector_docs.md)
- **Methods**: 

### Functions

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Get documents relevant to a query.

Args:
    query: String to find relevant documents for
    run_manager: The callbacks handler to use
Returns:
    List of relevant documents.
- **Line**: 59
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_vector.py:59](../libs/langchain/langchain_classic/retrievers/multi_vector_docs.md)
- **Arguments**: `self`, `query`

#### `_shim_docstore`

- **Type**: function
- **Description**: Function: _shim_docstore
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/retrievers/multi_vector.py:47](../libs/langchain/langchain_classic/retrievers/multi_vector_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `langchain_classic.storage._lc_store.create_kv_docstore`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.storage._lc_store.create_kv_docstore

#### `langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun

#### `langchain_core.callbacks.CallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForRetrieverRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `langchain_core.stores.BaseStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.stores.BaseStore

#### `langchain_core.stores.ByteStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.stores.ByteStore

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `BaseStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `ByteStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Enumerator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Marginal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Maximal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Relevance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Retrieve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `_aget_relevant_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `_lc_store`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `amax_marginal_relevance_search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `amget`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `asimilarity_search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `asimilarity_search_with_relevance_scores`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `backing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `byte_store`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `create_kv_docstore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `doc_id`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `docstore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/multi_vector.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
