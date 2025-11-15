# Keywords: libs/core/langchain_core/document_loaders/langsmith.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/document_loaders/langsmith.py`.

---

### Classs

#### `LangSmithLoader`

- **Type**: class
- **Description**: Load LangSmith Dataset examples as `Document` objects.

Loads the example inputs as the `Document` page content and places the entire
example into the `Document` metadata. This allows you to easily cr
- **Line**: 16
- **Reference**: [libs/core/langchain_core/document_loaders/langsmith.py:16](../libs/core/langchain_core/document_loaders/langsmith_docs.md)
- **Methods**: `__init__`, `lazy_load`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a LangSmith loader.

Args:
    dataset_id: The ID of the dataset to filter by.
    dataset_name: The name of the dataset to filter by.
    content_key: The inputs key to set as Document page co
- **Line**: 39
- **Reference**: [libs/core/langchain_core/document_loaders/langsmith.py:39](../libs/core/langchain_core/document_loaders/langsmith_docs.md)
- **Arguments**: `self`

#### `_stringify`

- **Type**: function
- **Description**: Function: _stringify
- **Line**: 128
- **Reference**: [libs/core/langchain_core/document_loaders/langsmith.py:128](../libs/core/langchain_core/document_loaders/langsmith_docs.md)
- **Arguments**: `x`

#### `lazy_load`

- **Type**: function
- **Description**: Function: lazy_load
- **Line**: 104
- **Reference**: [libs/core/langchain_core/document_loaders/langsmith.py:104](../libs/core/langchain_core/document_loaders/langsmith_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `datetime`

- **Type**: import
- **Description**: Imported module or function: datetime

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.document_loaders.base.BaseLoader`

- **Type**: import
- **Description**: Imported module or function: langchain_core.document_loaders.base.BaseLoader

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langsmith.Client`

- **Type**: import
- **Description**: Imported module or function: langsmith.Client

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `BaseLoader`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Dataset`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `LangSmithClient`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Lazy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Loads`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Stringify`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `URLs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `_client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `apply`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `as_of`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `client_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/document_loaders/langsmith.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
