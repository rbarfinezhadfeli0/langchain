# Keywords: libs/core/langchain_core/indexing/in_memory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/indexing/in_memory.py`.

---

### Classs

#### `InMemoryDocumentIndex`

- **Type**: class
- **Description**: In memory document index.

This is an in-memory document index that stores documents in a dictionary.

It provides a simple search API that returns documents by the number of
counts the given query ap
- **Line**: 19
- **Reference**: [libs/core/langchain_core/indexing/in_memory.py:19](../libs/core/langchain_core/indexing/in_memory_docs.md)
- **Methods**: `upsert`, `delete`, `get`, `_get_relevant_documents`

### Functions

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 94
- **Reference**: [libs/core/langchain_core/indexing/in_memory.py:94](../libs/core/langchain_core/indexing/in_memory_docs.md)
- **Arguments**: `self`, `query`

#### `delete`

- **Type**: function
- **Description**: Delete by IDs.

Args:
    ids: List of IDs to delete.

Raises:
    ValueError: If IDs is None.

Returns:
    A response object that contains the list of IDs that were successfully
    deleted and the 
- **Line**: 61
- **Reference**: [libs/core/langchain_core/indexing/in_memory.py:61](../libs/core/langchain_core/indexing/in_memory_docs.md)
- **Arguments**: `self`, `ids`

#### `get`

- **Type**: function
- **Description**: Function: get
- **Line**: 90
- **Reference**: [libs/core/langchain_core/indexing/in_memory.py:90](../libs/core/langchain_core/indexing/in_memory_docs.md)
- **Arguments**: 

#### `upsert`

- **Type**: function
- **Description**: Upsert documents into the index.

Args:
    items: Sequence of documents to add to the index.
    **kwargs: Additional keyword arguments.

Returns:
    A response object that contains the list of IDs 
- **Line**: 32
- **Reference**: [libs/core/langchain_core/indexing/in_memory.py:32](../libs/core/langchain_core/indexing/in_memory_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core._api.beta`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.beta

#### `langchain_core.callbacks.CallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForRetrieverRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.indexing.UpsertResponse`

- **Type**: import
- **Description**: Imported module or function: langchain_core.indexing.UpsertResponse

#### `langchain_core.indexing.base.DeleteResponse`

- **Type**: import
- **Description**: Imported module or function: langchain_core.indexing.base.DeleteResponse

#### `langchain_core.indexing.base.DocumentIndex`

- **Type**: import
- **Description**: Imported module or function: langchain_core.indexing.base.DocumentIndex

#### `operator`

- **Type**: import
- **Description**: Imported module or function: operator

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `DeleteResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `DocumentIndex`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Introduced`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Underlying`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `Upsert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `UpsertResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `abstraction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `appears`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `beta`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `change`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `counts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `counts_by_doc`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `deleted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `deletion`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `failed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py

#### `index`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/indexing/in_memory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
