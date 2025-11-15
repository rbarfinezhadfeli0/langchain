# Keywords: libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py`.

---

### Classs

#### `MockVectorStore`

- **Type**: class
- **Description**: Mock invalid vector store.
- **Line**: 32
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:32](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Methods**: `add_texts`, `similarity_search`, `from_texts`, `_similarity_search_with_relevance_scores`

### Functions

#### `_get_example_memories`

- **Type**: function
- **Description**: Function: _get_example_memories
- **Line**: 19
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:19](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `k`

#### `_similarity_search_with_relevance_scores`

- **Type**: function
- **Description**: Function: _similarity_search_with_relevance_scores
- **Line**: 65
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:65](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `self`, `query`, `k`

#### `add_texts`

- **Type**: function
- **Description**: Function: add_texts
- **Line**: 36
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:36](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`

#### `from_texts`

- **Type**: function
- **Description**: Function: from_texts
- **Line**: 55
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:55](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `cls`, `texts`, `embedding`, `metadatas`

#### `similarity_search`

- **Type**: function
- **Description**: Function: similarity_search
- **Line**: 45
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:45](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `self`, `query`, `k`

#### `test__get_hours_passed`

- **Type**: function
- **Description**: Function: test__get_hours_passed
- **Line**: 91
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:91](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: 

#### `test_add_documents`

- **Type**: function
- **Description**: Function: test_add_documents
- **Line**: 180
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:180](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `time_weighted_retriever`

#### `test_get_combined_score`

- **Type**: function
- **Description**: Function: test_get_combined_score
- **Line**: 99
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:99](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `time_weighted_retriever`

#### `test_get_salient_docs`

- **Type**: function
- **Description**: Function: test_get_salient_docs
- **Line**: 120
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:120](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `time_weighted_retriever`

#### `test_invoke`

- **Type**: function
- **Description**: Function: test_invoke
- **Line**: 144
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:144](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: `time_weighted_retriever`

#### `time_weighted_retriever`

- **Type**: function
- **Description**: Function: time_weighted_retriever
- **Line**: 83
- **Reference**: [libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py:83](../libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `datetime.timedelta`

- **Type**: import
- **Description**: Imported module or function: datetime.timedelta

#### `langchain_classic.retrievers.time_weighted_retriever.TimeWeightedVectorStoreRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.retrievers.time_weighted_retriever.TimeWeightedVectorStoreRetriever

#### `langchain_classic.retrievers.time_weighted_retriever._get_hours_passed`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.retrievers.time_weighted_retriever._get_hours_passed

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `TimeWeightedVectorStoreRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `_asimilarity_search_with_relevance_scores`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `_get_combined_score`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `_get_hours_passed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `aadd_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `add_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `added_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `aget_salient_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `approx`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `buffer_idx`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `close`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `combined_score`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `current_time`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `datetime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `decay_rate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `docs_and_scores`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `expected_hours_passed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `expected_score`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `fixture`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `get_salient_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `hours`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `hours_passed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/retrievers/test_time_weighted_retriever.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
