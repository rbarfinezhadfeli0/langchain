# Keywords: libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py`.

---

### Functions

#### `test_from_texts_passed_optimizers_config_and_on_disk_payload`

- **Type**: function
- **Description**: Function: test_from_texts_passed_optimizers_config_and_on_disk_payload
- **Line**: 353
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:353](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`, `sparse_vector_name`

#### `test_qdrant_from_texts_raises_error_on_different_dimensionality`

- **Type**: function
- **Description**: Test if Qdrant.from_texts raises an exception if dimensionality doesn't match.
- **Line**: 158
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:158](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`

#### `test_qdrant_from_texts_raises_error_on_different_distance`

- **Type**: function
- **Description**: Test if Qdrant.from_texts raises an exception if distance does not match.
- **Line**: 237
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:237](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`

#### `test_qdrant_from_texts_raises_error_on_different_vector_name`

- **Type**: function
- **Description**: Test if Qdrant.from_texts raises an exception if vector name does not match.
- **Line**: 201
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:201](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `first_vector_name`, `second_vector_name`, `retrieval_mode`

#### `test_qdrant_from_texts_recreates_collection_on_force_recreate`

- **Type**: function
- **Description**: Function: test_qdrant_from_texts_recreates_collection_on_force_recreate
- **Line**: 275
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:275](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`, `sparse_vector_name`

#### `test_qdrant_from_texts_reuses_same_collection`

- **Type**: function
- **Description**: Test if Qdrant.from_texts reuses the same collection.
- **Line**: 119
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:119](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `retrieval_mode`, `vector_name`, `sparse_vector_name`

#### `test_qdrant_from_texts_stores_embeddings_as_named_vectors`

- **Type**: function
- **Description**: Test end to end Qdrant.from_texts stores named vectors if name is provided.
- **Line**: 81
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:81](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `retrieval_mode`, `vector_name`, `sparse_vector_name`

#### `test_qdrant_from_texts_stores_ids`

- **Type**: function
- **Description**: Test end to end Qdrant.from_texts stores provided ids.
- **Line**: 44
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:44](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `batch_size`, `vector_name`, `sparse_vector_name`, `location`, `retrieval_mode`

#### `test_qdrant_from_texts_stores_metadatas`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 318
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:318](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `content_payload_key`, `metadata_payload_key`, `vector_name`, `retrieval_mode`, `sparse_vector_name`

#### `test_vectorstore_from_texts`

- **Type**: function
- **Description**: Test end to end Qdrant.from_texts stores texts.
- **Line**: 21
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py:21](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts_docs.md)
- **Arguments**: `location`, `retrieval_mode`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_qdrant.QdrantVectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.QdrantVectorStore

#### `langchain_qdrant.RetrievalMode`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.RetrievalMode

#### `langchain_qdrant.qdrant.QdrantVectorStoreError`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.qdrant.QdrantVectorStoreError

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

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

### Identifiers

#### `COSINE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `ConsistentFakeEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `ConsistentFakeSparseEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `EUCLID`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `Ipsum`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `Lorem`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `OptimizersConfigDiff`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `Qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `QdrantVectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `QdrantVectorStoreError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `RetrievalMode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `Selected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `aedc`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `amet`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `assert_documents_equals`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `barizda`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `collection`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `collection_create_options`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `collection_info`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `collection_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `common`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `configured`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `construction`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `content_payload_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `dense`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `dimensional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `dimensionality`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `dimensions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `docsearch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `doesn`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py

#### `dolor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_from_texts.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
