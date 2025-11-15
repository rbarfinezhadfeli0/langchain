# Keywords: libs/core/langchain_core/indexing/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/indexing/base.py`.

---

### Classs

#### `DeleteResponse`

- **Type**: class
- **Description**: A generic response for delete operation.

The fields in this response are optional and whether the `VectorStore`
returns them or not is up to the implementation.
- **Line**: 460
- **Reference**: [libs/core/langchain_core/indexing/base.py:460](../libs/core/langchain_core/indexing/base_docs.md)
- **Methods**: 

#### `DocumentIndex`

- **Type**: class
- **Description**: A document retriever that supports indexing operations.

This indexing interface is designed to be a generic abstraction for storing and
querying documents that has an ID and metadata associated with 
- **Line**: 497
- **Reference**: [libs/core/langchain_core/indexing/base.py:497](../libs/core/langchain_core/indexing/base_docs.md)
- **Methods**: `upsert`, `delete`, `get`

#### `InMemoryRecordManager`

- **Type**: class
- **Description**: An in-memory record manager for testing purposes.
- **Line**: 240
- **Reference**: [libs/core/langchain_core/indexing/base.py:240](../libs/core/langchain_core/indexing/base_docs.md)
- **Methods**: `__init__`, `create_schema`, `get_time`, `update`, `exists`, `list_keys`, `delete_keys`

#### `RecordManager`

- **Type**: class
- **Description**: Abstract base class representing the interface for a record manager.

The record manager abstraction is used by the langchain indexing API.

The record manager keeps track of which documents have been
- **Line**: 22
- **Reference**: [libs/core/langchain_core/indexing/base.py:22](../libs/core/langchain_core/indexing/base_docs.md)
- **Methods**: `__init__`, `create_schema`, `get_time`, `update`, `exists`, `list_keys`, `delete_keys`

#### `UpsertResponse`

- **Type**: class
- **Description**: A generic response for upsert operations.

The upsert response will be used by abstractions that implement an upsert
operation for content that can be upserted by ID.

Upsert APIs that accept inputs w
- **Line**: 434
- **Reference**: [libs/core/langchain_core/indexing/base.py:434](../libs/core/langchain_core/indexing/base_docs.md)
- **Methods**: 

#### `_Record`

- **Type**: class
- **Description**: Class definition: _Record
- **Line**: 235
- **Reference**: [libs/core/langchain_core/indexing/base.py:235](../libs/core/langchain_core/indexing/base_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the in-memory record manager.

Args:
    namespace: The namespace for the record manager.
- **Line**: 243
- **Reference**: [libs/core/langchain_core/indexing/base.py:243](../libs/core/langchain_core/indexing/base_docs.md)
- **Arguments**: `self`, `namespace`

#### `create_schema`

- **Type**: function
- **Description**: In-memory schema creation is simply ensuring the structure is initialized.
- **Line**: 255
- **Reference**: [libs/core/langchain_core/indexing/base.py:255](../libs/core/langchain_core/indexing/base_docs.md)
- **Arguments**: `self`

#### `delete`

- **Type**: function
- **Description**: Delete by IDs or other criteria.

Calling delete without any input parameters should raise a ValueError!

Args:
    ids: List of IDs to delete.
    **kwargs: Additional keyword arguments. This is up t
- **Line**: 565
- **Reference**: [libs/core/langchain_core/indexing/base.py:565](../libs/core/langchain_core/indexing/base_docs.md)
- **Arguments**: `self`, `ids`

#### `delete_keys`

- **Type**: function
- **Description**: Delete specified records from the database.

Args:
    keys: A list of keys to delete.
- **Line**: 415
- **Reference**: [libs/core/langchain_core/indexing/base.py:415](../libs/core/langchain_core/indexing/base_docs.md)
- **Arguments**: `self`, `keys`

#### `exists`

- **Type**: function
- **Description**: Check if the provided keys exist in the database.

Args:
    keys: A list of keys to check.

Returns:
    A list of boolean values indicating the existence of each key.
- **Line**: 330
- **Reference**: [libs/core/langchain_core/indexing/base.py:330](../libs/core/langchain_core/indexing/base_docs.md)
- **Arguments**: `self`, `keys`

#### `get`

- **Type**: function
- **Description**: Get documents by id.

Fewer documents may be returned than requested if some IDs are not found or
if there are duplicated IDs.

Users should not assume that the order of the returned documents matches
- **Line**: 605
- **Reference**: [libs/core/langchain_core/indexing/base.py:605](../libs/core/langchain_core/indexing/base_docs.md)
- **Arguments**: 

#### `get_time`

- **Type**: function
- **Description**: Function: get_time
- **Line**: 262
- **Reference**: [libs/core/langchain_core/indexing/base.py:262](../libs/core/langchain_core/indexing/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc`

- **Type**: import
- **Description**: Imported module or function: abc

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Calling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Deleting`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Fetching`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Fewer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Length`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Searching`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Storing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Upsert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Users`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `Using`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `ability`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `abstraction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `abstractions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py

#### `acreate_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
