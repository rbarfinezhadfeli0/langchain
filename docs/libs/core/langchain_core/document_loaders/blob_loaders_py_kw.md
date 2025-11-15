# Keywords: libs/core/langchain_core/document_loaders/blob_loaders.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/document_loaders/blob_loaders.py`.

---

### Classs

#### `BlobLoader`

- **Type**: class
- **Description**: Abstract interface for blob loaders implementation.

Implementer should be able to load raw content from a storage system according
to some criteria and return the raw content lazily as a stream of bl
- **Line**: 20
- **Reference**: [libs/core/langchain_core/document_loaders/blob_loaders.py:20](../libs/core/langchain_core/document_loaders/blob_loaders_docs.md)
- **Methods**: `yield_blobs`

### Functions

#### `yield_blobs`

- **Type**: function
- **Description**: A lazy loader for raw data represented by LangChain's `Blob` object.

Returns:
    A generator over blobs
- **Line**: 28
- **Reference**: [libs/core/langchain_core/document_loaders/blob_loaders.py:28](../libs/core/langchain_core/document_loaders/blob_loaders_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `langchain_core.documents.base.Blob`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.base.Blob

#### `langchain_core.documents.base.PathLike`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.base.PathLike

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Blob`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Blobs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Implementer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Loaders`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `PathLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Pathlike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `according`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `blob`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `blobs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `compatibility`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `criteria`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `decoupling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `export`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `facilitate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `goal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `interface`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `lazily`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `lazy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `loader`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `loaders`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `loading`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `object`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `over`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py

#### `parsing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/blob_loaders.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
