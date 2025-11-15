# Keywords: libs/core/langchain_core/documents/transformers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/documents/transformers.py`.

---

### Classs

#### `BaseDocumentTransformer`

- **Type**: class
- **Description**: Abstract base class for document transformation.

A document transformation takes a sequence of `Document` objects and returns a
sequence of transformed `Document` objects.

Example:
    ```python
   
- **Line**: 16
- **Reference**: [libs/core/langchain_core/documents/transformers.py:16](../libs/core/langchain_core/documents/transformers_docs.md)
- **Methods**: `transform_documents`

### Functions

#### `transform_documents`

- **Type**: function
- **Description**: Transform a list of documents.

Args:
    documents: A sequence of `Document` objects to be transformed.

Returns:
    A sequence of transformed `Document` objects.
- **Line**: 54
- **Reference**: [libs/core/langchain_core/documents/transformers.py:54](../libs/core/langchain_core/documents/transformers_docs.md)
- **Arguments**: `self`, `documents`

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

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.runnables.config.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.run_in_executor

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `EmbeddingsRedundantFilter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `Transform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `_filter_similar_embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `_get_embeddings_from_stateful_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `atransform_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `cosine_similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `embedded_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `get_stateful_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `included_idxs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `objects`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `raise`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `run_in_executor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py

#### `self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/transformers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
