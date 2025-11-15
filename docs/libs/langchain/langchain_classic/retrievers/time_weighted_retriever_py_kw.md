# Keywords: libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py`.

---

### Classs

#### `TimeWeightedVectorStoreRetriever`

- **Type**: class
- **Description**: Time Weighted Vector Store Retriever.

Retriever that combines embedding similarity with recency in retrieving values.
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:21](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Methods**: `_document_get_date`, `_get_combined_score`, `get_salient_docs`, `_get_rescored_docs`, `_get_relevant_documents`, `add_documents`

### Functions

#### `_document_get_date`

- **Type**: function
- **Description**: Return the value of the date field of a document.
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:56](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Arguments**: `self`, `field`, `document`

#### `_get_combined_score`

- **Type**: function
- **Description**: Return the combined score for a document.
- **Line**: 64
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:64](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Arguments**: `self`, `document`, `vector_relevance`, `current_time`

#### `_get_hours_passed`

- **Type**: function
- **Description**: Get the hours passed between two datetimes.
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:16](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Arguments**: `time`, `ref_time`

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 135
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:135](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Arguments**: `self`, `query`

#### `_get_rescored_docs`

- **Type**: function
- **Description**: Function: _get_rescored_docs
- **Line**: 115
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:115](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Arguments**: `self`, `docs_and_scores`

#### `add_documents`

- **Type**: function
- **Description**: Add documents to vectorstore.
- **Line**: 164
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:164](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Arguments**: `self`, `documents`

#### `get_salient_docs`

- **Type**: function
- **Description**: Return documents that are salient to the query.
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py:83](../libs/langchain/langchain_classic/retrievers/time_weighted_retriever_docs.md)
- **Arguments**: `self`, `query`

### Imports

#### `copy.deepcopy`

- **Type**: import
- **Description**: Imported module or function: copy.deepcopy

#### `datetime`

- **Type**: import
- **Description**: Imported module or function: datetime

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

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Other`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Store`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Time`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Vector`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `Weighted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `_aget_relevant_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `aadd_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `accessed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `aget_salient_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `aren`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `asimilarity_search_with_relevance_scores`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `assign`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `assigns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `buffer_idx`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `buffered_doc`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `combined`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `combines`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `considered`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `copy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `created_at`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `current_time`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `date`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `datetimes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py

#### `decay`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/time_weighted_retriever.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
