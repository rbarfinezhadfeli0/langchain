# Keywords: libs/partners/qdrant/tests/integration_tests/test_add_texts.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/tests/integration_tests/test_add_texts.py`.

---

### Functions

#### `test_qdrant_add_documents_extends_existing_collection`

- **Type**: function
- **Description**: Test end to end construction and search.
- **Line**: 17
- **Reference**: [libs/partners/qdrant/tests/integration_tests/test_add_texts.py:17](../libs/partners/qdrant/tests/integration_tests/test_add_texts_docs.md)
- **Arguments**: `batch_size`, `vector_name`

#### `test_qdrant_add_texts_returns_all_ids`

- **Type**: function
- **Description**: Test end to end Qdrant.add_texts returns unique ids.
- **Line**: 42
- **Reference**: [libs/partners/qdrant/tests/integration_tests/test_add_texts.py:42](../libs/partners/qdrant/tests/integration_tests/test_add_texts_docs.md)
- **Arguments**: `batch_size`

#### `test_qdrant_add_texts_stores_duplicated_texts`

- **Type**: function
- **Description**: Test end to end Qdrant.add_texts stores duplicated texts separately.
- **Line**: 57
- **Reference**: [libs/partners/qdrant/tests/integration_tests/test_add_texts.py:57](../libs/partners/qdrant/tests/integration_tests/test_add_texts_docs.md)
- **Arguments**: `vector_name`

#### `test_qdrant_add_texts_stores_embeddings_as_named_vectors`

- **Type**: function
- **Description**: Test end to end Qdrant.add_texts stores named vectors if name is provided.
- **Line**: 111
- **Reference**: [libs/partners/qdrant/tests/integration_tests/test_add_texts.py:111](../libs/partners/qdrant/tests/integration_tests/test_add_texts_docs.md)
- **Arguments**: `vector_name`

#### `test_qdrant_add_texts_stores_ids`

- **Type**: function
- **Description**: Test end to end Qdrant.add_texts stores provided ids.
- **Line**: 82
- **Reference**: [libs/partners/qdrant/tests/integration_tests/test_add_texts.py:82](../libs/partners/qdrant/tests/integration_tests/test_add_texts_docs.md)
- **Arguments**: `batch_size`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_qdrant.Qdrant`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.Qdrant

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `qdrant_client.QdrantClient`

- **Type**: import
- **Description**: Imported module or function: qdrant_client.QdrantClient

#### `qdrant_client.http.models`

- **Type**: import
- **Description**: Imported module or function: qdrant_client.http.models

#### `tests.integration_tests.common.ConsistentFakeEmbeddings`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.common.ConsistentFakeEmbeddings

#### `tests.integration_tests.common.assert_documents_equals`

- **Type**: import
- **Description**: Imported module or function: tests.integration_tests.common.assert_documents_equals

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

### Identifiers

#### `COSINE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `ConsistentFakeEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `Qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `QdrantClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `Thus`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `VectorParams`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `add_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `add_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `aedc`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `amet`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `assert_documents_equals`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `cdc1aa36`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `collection_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `common`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `computed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `construction`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `d6ab`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `docsearch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `dolor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `duplicated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `embed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `fa38d572`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `first`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `foobar`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `foobaz`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `from_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `http`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/test_add_texts.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
