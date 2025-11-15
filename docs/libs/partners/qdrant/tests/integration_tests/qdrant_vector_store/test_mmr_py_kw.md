# Keywords: libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py`.

---

### Functions

#### `test_invalid_qdrant_mmr_with_sparse`

- **Type**: function
- **Description**: Test end to end construction and MRR search.
- **Line**: 89
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py:89](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr_docs.md)
- **Arguments**: `location`, `content_payload_key`, `metadata_payload_key`, `retrieval_mode`, `vector_name`

#### `test_qdrant_mmr_search`

- **Type**: function
- **Description**: Test end to end construction and MRR search.
- **Line**: 26
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py:26](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr_docs.md)
- **Arguments**: `location`, `content_payload_key`, `metadata_payload_key`, `retrieval_mode`, `vector_name`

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

### Identifiers

#### `ConsistentFakeEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `ConsistentFakeSparseEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `Dense`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `EUCLID`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `FieldCondition`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `Hybrid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `MatchValue`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `QdrantVectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `QdrantVectorStoreError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `RetrievalMode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `assert_documents_equals`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `common`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `construction`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `content_payload_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `dense`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `docsearch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `excinfo`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `expected_message`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `fetch_k`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `filter_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `fixtures`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `from_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `hybrid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `integration_tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `lambda_mult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `langchain_qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `location`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `mark`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `match`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `max_marginal_relevance_search`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py

#### `metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_mmr.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
