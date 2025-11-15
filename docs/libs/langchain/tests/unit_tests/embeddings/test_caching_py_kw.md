# Keywords: libs/langchain/tests/unit_tests/embeddings/test_caching.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/embeddings/test_caching.py`.

---

### Classs

#### `MockEmbeddings`

- **Type**: class
- **Description**: Class definition: MockEmbeddings
- **Line**: 16
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:16](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Methods**: `embed_documents`, `embed_query`

### Functions

#### `cache_embeddings`

- **Type**: function
- **Description**: Create a cache backed embeddings.
- **Line**: 35
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:35](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

#### `cache_embeddings_batch`

- **Type**: function
- **Description**: Create a cache backed embeddings with a batch_size of 3.
- **Line**: 47
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:47](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

#### `cache_embeddings_with_query`

- **Type**: function
- **Description**: Create a cache backed embeddings with query caching.
- **Line**: 60
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:60](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

#### `custom_upper`

- **Type**: function
- **Description**: Function: custom_upper
- **Line**: 246
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:246](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: `text`

#### `embed_documents`

- **Type**: function
- **Description**: Function: embed_documents
- **Line**: 18
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:18](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Function: embed_query
- **Line**: 29
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:29](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: `self`, `text`

#### `test_blake2b_encoder`

- **Type**: function
- **Description**: Test that the blake2b encoder is used to encode keys in the cache store.
- **Line**: 161
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:161](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

#### `test_custom_encoder`

- **Type**: function
- **Description**: Test that a custom encoder can be used to encode keys in the cache store.
- **Line**: 241
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:241](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

#### `test_embed_cached_query`

- **Type**: function
- **Description**: Function: test_embed_cached_query
- **Line**: 104
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:104](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: `cache_embeddings_with_query`

#### `test_embed_documents`

- **Type**: function
- **Description**: Function: test_embed_documents
- **Line**: 73
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:73](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: `cache_embeddings`

#### `test_embed_documents_batch`

- **Type**: function
- **Description**: Function: test_embed_documents_batch
- **Line**: 84
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:84](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: `cache_embeddings_batch`

#### `test_embed_query`

- **Type**: function
- **Description**: Function: test_embed_query
- **Line**: 96
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:96](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: `cache_embeddings`

#### `test_sha1_warning_emitted_once`

- **Type**: function
- **Description**: Test that a warning is emitted when using SHA-1 as the default key encoder.
- **Line**: 218
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:218](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

#### `test_sha256_encoder`

- **Type**: function
- **Description**: Test that the sha256 encoder is used to encode keys in the cache store.
- **Line**: 180
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:180](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

#### `test_sha512_encoder`

- **Type**: function
- **Description**: Test that the sha512 encoder is used to encode keys in the cache store.
- **Line**: 199
- **Reference**: [libs/langchain/tests/unit_tests/embeddings/test_caching.py:199](../libs/langchain/tests/unit_tests/embeddings/test_caching_docs.md)
- **Arguments**: 

### Imports

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `hashlib`

- **Type**: import
- **Description**: Imported module or function: hashlib

#### `importlib`

- **Type**: import
- **Description**: Imported module or function: importlib

#### `langchain_classic.embeddings.CacheBackedEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.embeddings.CacheBackedEmbeddings

#### `langchain_classic.storage.in_memory.InMemoryStore`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.storage.in_memory.InMemoryStore

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `warnings`

- **Type**: import
- **Description**: Imported module or function: warnings

### Identifiers

#### `CacheBackedEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `InMemoryStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `MonkeyPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `Simulate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `Simulated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `__module__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `_warned_about_sha1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `a4d9`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `a62e`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `aembed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `aembed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `attr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `ayield_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `backed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `blake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `blake2b`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `c95cf2b52d12`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `caching`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `catch_warnings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `caught`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `codebase`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `demo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `disappear`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `doc_store`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `document_embedding_cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `document_embedding_store`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/embeddings/test_caching.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
