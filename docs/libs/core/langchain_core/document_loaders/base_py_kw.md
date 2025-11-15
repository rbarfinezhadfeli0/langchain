# Keywords: libs/core/langchain_core/document_loaders/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/document_loaders/base.py`.

---

### Classs

#### `BaseBlobParser`

- **Type**: class
- **Description**: Abstract interface for blob parsers.

A blob parser provides a way to parse raw data stored in a blob into one
or more `Document` objects.

The parser can be composed with blob loaders, making it easy
- **Line**: 116
- **Reference**: [libs/core/langchain_core/document_loaders/base.py:116](../libs/core/langchain_core/document_loaders/base_docs.md)
- **Methods**: `lazy_parse`, `parse`

#### `BaseLoader`

- **Type**: class
- **Description**: Interface for Document Loader.

Implementations should implement the lazy-loading method using generators
to avoid loading all documents into memory at once.

`load` is provided just for user convenie
- **Line**: 26
- **Reference**: [libs/core/langchain_core/document_loaders/base.py:26](../libs/core/langchain_core/document_loaders/base_docs.md)
- **Methods**: `load`, `load_and_split`, `lazy_load`

### Functions

#### `lazy_load`

- **Type**: function
- **Description**: A lazy loader for `Document`.

Yields:
    The `Document` objects.
- **Line**: 90
- **Reference**: [libs/core/langchain_core/document_loaders/base.py:90](../libs/core/langchain_core/document_loaders/base_docs.md)
- **Arguments**: `self`

#### `lazy_parse`

- **Type**: function
- **Description**: Lazy parsing interface.

Subclasses are required to implement this method.

Args:
    blob: `Blob` instance

Returns:
    Generator of `Document` objects
- **Line**: 127
- **Reference**: [libs/core/langchain_core/document_loaders/base.py:127](../libs/core/langchain_core/document_loaders/base_docs.md)
- **Arguments**: `self`, `blob`

#### `load`

- **Type**: function
- **Description**: Load data into `Document` objects.

Returns:
    The documents.
- **Line**: 37
- **Reference**: [libs/core/langchain_core/document_loaders/base.py:37](../libs/core/langchain_core/document_loaders/base_docs.md)
- **Arguments**: `self`

#### `load_and_split`

- **Type**: function
- **Description**: Load `Document` and split into chunks. Chunks are returned as `Document`.

!!! danger

    Do not override this method. It should be considered to be deprecated!

Args:
    text_splitter: `TextSplitte
- **Line**: 53
- **Reference**: [libs/core/langchain_core/document_loaders/base.py:53](../libs/core/langchain_core/document_loaders/base_docs.md)
- **Arguments**: `self`, `text_splitter`

#### `parse`

- **Type**: function
- **Description**: Eagerly parse the blob into a `Document` or list of `Document` objects.

This is a convenience method for interactive development environment.

Production applications should favor the `lazy_parse` me
- **Line**: 139
- **Reference**: [libs/core/langchain_core/document_loaders/base.py:139](../libs/core/langchain_core/document_loaders/base_docs.md)
- **Arguments**: `self`, `blob`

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

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.documents.base.Blob`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.base.Blob

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `langchain_text_splitters.RecursiveCharacterTextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.RecursiveCharacterTextSplitter

#### `langchain_text_splitters.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.TextSplitter

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Attention`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `B024`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Blob`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Eagerly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Implementations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Lazy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Loader`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Production`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `RecursiveCharacterTextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Subclasses`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `TextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Unable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `alazy_load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `aload`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `applications`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `blob`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
