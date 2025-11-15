# Keywords: libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py`.

---

### Classs

#### `EmbeddingsFilter`

- **Type**: class
- **Description**: Embeddings Filter.

Document compressor that uses embeddings to drop documents unrelated to the query.
- **Line**: 23
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py:23](../libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter_docs.md)
- **Methods**: `validate_params`, `compress_documents`

### Functions

#### `_get_similarity_function`

- **Type**: function
- **Description**: Function: _get_similarity_function
- **Line**: 11
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py:11](../libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter_docs.md)
- **Arguments**: 

#### `compress_documents`

- **Type**: function
- **Description**: Filter documents based on similarity of their embeddings to the query.
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py:56](../libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter_docs.md)
- **Arguments**: `self`, `documents`, `query`, `callbacks`

#### `validate_params`

- **Type**: function
- **Description**: Validate similarity parameters.
- **Line**: 48
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py:48](../libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_community.document_transformers.embeddings_redundant_filter._aget_embeddings_from_stateful_docs`

- **Type**: import
- **Description**: Imported module or function: langchain_community.document_transformers.embeddings_redundant_filter._aget_embeddings_from_stateful_docs

#### `langchain_community.document_transformers.embeddings_redundant_filter._get_embeddings_from_stateful_docs`

- **Type**: import
- **Description**: Imported module or function: langchain_community.document_transformers.embeddings_redundant_filter._get_embeddings_from_stateful_docs

#### `langchain_community.document_transformers.embeddings_redundant_filter.get_stateful_documents`

- **Type**: import
- **Description**: Imported module or function: langchain_community.document_transformers.embeddings_redundant_filter.get_stateful_documents

#### `langchain_community.utils.math.cosine_similarity`

- **Type**: import
- **Description**: Imported module or function: langchain_community.utils.math.cosine_similarity

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.BaseDocumentCompressor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.BaseDocumentCompressor

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.utils.pre_init`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pre_init

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `BaseDocumentCompressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Threshold`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `_aget_embeddings_from_stateful_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `_get_embeddings_from_stateful_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `acompress_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `aembed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `arange`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `argsort`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `community`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `comparing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `compressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `considered`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `cosine_similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `determining`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `document_transformers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `drop`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py

#### `embed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/embeddings_filter.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
