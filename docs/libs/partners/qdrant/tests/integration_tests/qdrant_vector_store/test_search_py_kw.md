# Keywords: libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py`.

---

### Functions

#### `test_as_retriever_sparse_mode`

- **Type**: function
- **Description**: Test that as_retriever() works in SPARSE mode.
- **Line**: 350
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:350](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`

#### `test_as_retriever_sparse_mode_with_search_kwargs`

- **Type**: function
- **Description**: Test as_retriever() with custom search_kwargs in SPARSE mode.
- **Line**: 386
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:386](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`

#### `test_embeddings_property_dense_mode`

- **Type**: function
- **Description**: Test that embeddings property returns embedding object in DENSE mode.
- **Line**: 333
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:333](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`

#### `test_embeddings_property_sparse_mode`

- **Type**: function
- **Description**: Test that embeddings property returns None in SPARSE mode.
- **Line**: 315
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:315](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`

#### `test_relevance_search_with_threshold`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 178
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:178](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `vector_name`

#### `test_relevance_search_with_threshold_and_filter`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 209
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:209](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `content_payload_key`, `metadata_payload_key`, `vector_name`

#### `test_similarity_relevance_search_no_threshold`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 150
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:150](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `vector_name`

#### `test_similarity_search`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 18
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:18](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`, `batch_size`

#### `test_similarity_search_by_vector`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 46
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:46](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `content_payload_key`, `metadata_payload_key`, `vector_name`, `batch_size`

#### `test_similarity_search_filters`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 107
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:107](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `metadata_payload_key`, `retrieval_mode`

#### `test_similarity_search_filters_with_qdrant_filters`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 260
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:260](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `content_payload_key`, `metadata_payload_key`, `retrieval_mode`

#### `test_similarity_search_with_score_by_vector`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 76
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py:76](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search_docs.md)
- **Arguments**: `location`, `content_payload_key`, `metadata_payload_key`, `vector_name`, `batch_size`

### Imports

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_qdrant.QdrantVectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.QdrantVectorStore

#### `langchain_qdrant.RetrievalMode`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.RetrievalMode

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `qdrant_client.models`

- **Type**: import
- **Description**: Imported module or function: qdrant_client.models

#### `tests.integration_tests.common.ConsistentFakeEmbeddings`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.common.ConsistentFakeEmbeddings

#### `tests.integration_tests.common.ConsistentFakeSparseEmbeddings`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.common.ConsistentFakeSparseEmbeddings

#### `tests.integration_tests.common.assert_documents_equals`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.common.assert_documents_equals

#### `tests.integration_tests.fixtures.qdrant_locations`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.fixtures.qdrant_locations

#### `tests.integration_tests.fixtures.retrieval_modes`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.fixtures.retrieval_modes

### Identifiers

#### `ConsistentFakeEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `ConsistentFakeSparseEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `DENSE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `Data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `FieldCondition`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `Machine`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `MatchAny`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `MatchValue`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `QdrantVectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `RetrievalMode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `SPARSE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `add_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `almost`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `analysis`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `as_retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `assert_documents_equals`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `collection`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `common`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `construction`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `content_payload_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `creation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `dense`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `details`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `docsearch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `embed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `exact`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `exactly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `fixtures`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py

#### `from_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_search.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
