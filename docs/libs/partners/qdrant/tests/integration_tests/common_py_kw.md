# Keywords: libs/partners/qdrant/tests/integration_tests/common.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/tests/integration_tests/common.py`.

---

### Classs

#### `ConsistentFakeEmbeddings`

- **Type**: class
- **Description**: Fake embeddings which remember all the texts seen so far to return consistent
vectors for the same texts.
- **Line**: 33
- **Reference**: [libs/partners/qdrant/tests/integration_tests/common.py:33](../libs/partners/qdrant/tests/integration_tests/common_docs.md)
- **Methods**: `__init__`, `embed_documents`, `embed_query`

#### `ConsistentFakeSparseEmbeddings`

- **Type**: class
- **Description**: Fake sparse embeddings which remembers all the texts seen so far
"to return consistent vectors for the same texts.
- **Line**: 61
- **Reference**: [libs/partners/qdrant/tests/integration_tests/common.py:61](../libs/partners/qdrant/tests/integration_tests/common_docs.md)
- **Methods**: `__init__`, `embed_documents`, `embed_query`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 66
- **Reference**: [libs/partners/qdrant/tests/integration_tests/common.py:66](../libs/partners/qdrant/tests/integration_tests/common_docs.md)
- **Arguments**: `self`, `dimensionality`

#### `assert_documents_equals`

- **Type**: function
- **Description**: Function: assert_documents_equals
- **Line**: 18
- **Reference**: [libs/partners/qdrant/tests/integration_tests/common.py:18](../libs/partners/qdrant/tests/integration_tests/common_docs.md)
- **Arguments**: `actual`, `expected`

#### `embed_documents`

- **Type**: function
- **Description**: Return consistent embeddings for each text seen so far.
- **Line**: 70
- **Reference**: [libs/partners/qdrant/tests/integration_tests/common.py:70](../libs/partners/qdrant/tests/integration_tests/common_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Return consistent embeddings for the text, if seen before, or a constant
one if the text is unknown.
- **Line**: 82
- **Reference**: [libs/partners/qdrant/tests/integration_tests/common.py:82](../libs/partners/qdrant/tests/integration_tests/common_docs.md)
- **Arguments**: `self`, `text`

#### `qdrant_running_locally`

- **Type**: function
- **Description**: Check if Qdrant is running at http://localhost:6333.
- **Line**: 8
- **Reference**: [libs/partners/qdrant/tests/integration_tests/common.py:8](../libs/partners/qdrant/tests/integration_tests/common_docs.md)
- **Arguments**: 

### Imports

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_qdrant.SparseEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.SparseEmbeddings

#### `langchain_qdrant.SparseVector`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.SparseVector

#### `requests`

- **Type**: import
- **Description**: Imported module or function: requests

### Identifiers

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `ConnectionError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `Qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `SparseEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `SparseVector`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `Timeout`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `_collection_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `actual_doc`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `constant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `dimensionality`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `engine`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `expected_doc`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `http`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `index`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `indices`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `json`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `known_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `langchain_qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `localhost`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `out_vectors`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `page_content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `range`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py

#### `remember`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/tests/integration_tests/common.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
