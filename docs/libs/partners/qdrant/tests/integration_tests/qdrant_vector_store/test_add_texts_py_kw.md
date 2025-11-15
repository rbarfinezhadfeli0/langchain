# Keywords: libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py`.

---

### Functions

#### `test_qdrant_add_documents_extends_existing_collection`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 24
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py:24](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`, `sparse_vector_name`

#### `test_qdrant_add_texts_returns_all_ids`

- **Type**: function
- **Description**: Test end to end Qdrant.add_texts returns unique ids.
- **Line**: 55
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py:55](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`, `sparse_vector_name`, `batch_size`

#### `test_qdrant_add_texts_stores_duplicated_texts`

- **Type**: function
- **Description**: Test end to end Qdrant.add_texts stores duplicated texts separately.
- **Line**: 82
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py:82](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts_docs.md)
- **Arguments**: `location`, `vector_name`

#### `test_qdrant_add_texts_stores_ids`

- **Type**: function
- **Description**: Test end to end Qdrant.add_texts stores provided ids.
- **Line**: 113
- **Reference**: [libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py:113](../libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts_docs.md)
- **Arguments**: `location`, `vector_name`, `retrieval_mode`, `sparse_vector_name`, `batch_size`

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

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `qdrant_client.QdrantClient`

- **Type**: import
- **Description**: Imported module or function: qdrant_client.QdrantClient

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
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `ConsistentFakeEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `ConsistentFakeSparseEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `Qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `QdrantClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `QdrantVectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `RetrievalMode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `VectorParams`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `add_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `add_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `aedc`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `assert_documents_equals`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `collection_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `common`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `construction`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `docsearch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `duplicated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `fa38d572`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `fixtures`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `foobar`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `foobaz`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `from_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `get_by_ids`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `integration_tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `langchain_qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `location`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `mark`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `new_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py

#### `page_content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/qdrant_vector_store/test_add_texts.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
