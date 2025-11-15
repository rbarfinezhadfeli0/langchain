# Keywords: libs/core/langchain_core/indexing/api.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/indexing/api.py`.

---

### Classs

#### `IndexingException`

- **Type**: class
- **Description**: Raised when an indexing operation fails.
- **Line**: 147
- **Reference**: [libs/core/langchain_core/indexing/api.py:147](../libs/core/langchain_core/indexing/api_docs.md)
- **Methods**: 

#### `IndexingResult`

- **Type**: class
- **Description**: Return a detailed a breakdown of the result of the indexing operation.
- **Line**: 266
- **Reference**: [libs/core/langchain_core/indexing/api.py:266](../libs/core/langchain_core/indexing/api_docs.md)
- **Methods**: 

#### `_HashedDocument`

- **Type**: class
- **Description**: Class definition: _HashedDocument
- **Line**: 229
- **Reference**: [libs/core/langchain_core/indexing/api.py:229](../libs/core/langchain_core/indexing/api_docs.md)
- **Methods**: `__init__`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Raise an error if this class is instantiated.
- **Line**: 230
- **Reference**: [libs/core/langchain_core/indexing/api.py:230](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `self`

#### `_batch`

- **Type**: function
- **Description**: Utility batching function.
- **Line**: 91
- **Reference**: [libs/core/langchain_core/indexing/api.py:91](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `size`, `iterable`

#### `_calculate_hash`

- **Type**: function
- **Description**: Return a hexadecimal digest of *text* using *algorithm*.
- **Line**: 151
- **Reference**: [libs/core/langchain_core/indexing/api.py:151](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `text`, `algorithm`

#### `_deduplicate_in_order`

- **Type**: function
- **Description**: Deduplicate a list of hashed documents while preserving order.
- **Line**: 133
- **Reference**: [libs/core/langchain_core/indexing/api.py:133](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `hashed_documents`

#### `_delete`

- **Type**: function
- **Description**: Function: _delete
- **Line**: 241
- **Reference**: [libs/core/langchain_core/indexing/api.py:241](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `vector_store`, `ids`

#### `_get_document_with_hash`

- **Type**: function
- **Description**: Calculate a hash of the document, and assign it to the uid.

When using one of the predefined hashing algorithms, the hash is calculated
by hashing the content and the metadata of the document.

Args:
- **Line**: 169
- **Reference**: [libs/core/langchain_core/indexing/api.py:169](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `document`

#### `_get_source_id_assigner`

- **Type**: function
- **Description**: Get the source id from the document.
- **Line**: 116
- **Reference**: [libs/core/langchain_core/indexing/api.py:116](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `source_id_key`

#### `_hash_nested_dict`

- **Type**: function
- **Description**: Hash a nested dictionary to a UUID using the configured algorithm.
- **Line**: 83
- **Reference**: [libs/core/langchain_core/indexing/api.py:83](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `data`

#### `_hash_string`

- **Type**: function
- **Description**: Hash *input_string* to a deterministic UUID using the configured algorithm.
- **Line**: 73
- **Reference**: [libs/core/langchain_core/indexing/api.py:73](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `input_string`

#### `_hash_string_to_uuid`

- **Type**: function
- **Description**: Hashes a string and returns the corresponding UUID.
- **Line**: 44
- **Reference**: [libs/core/langchain_core/indexing/api.py:44](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: `input_string`

#### `_warn_about_sha1`

- **Type**: function
- **Description**: Emit a one-time warning about SHA-1 collision weaknesses.
- **Line**: 55
- **Reference**: [libs/core/langchain_core/indexing/api.py:55](../libs/core/langchain_core/indexing/api_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.AsyncIterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterable

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Assign`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `AsyncIterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Avoiding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `BaseLoader`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Batch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Checking`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Clean`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Cleans`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Count`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Deduplicate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `DocumentIndex`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Emit`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Force`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Global`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Hash`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Hashes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Hashing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Index`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Indexing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `LangChainException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Magic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Mark`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/api.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
