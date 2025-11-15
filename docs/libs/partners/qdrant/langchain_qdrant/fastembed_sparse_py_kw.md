# Keywords: libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py`.

---

### Classs

#### `FastEmbedSparse`

- **Type**: class
- **Description**: An interface for sparse embedding models to use with Qdrant.
- **Line**: 11
- **Reference**: [libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py:11](../libs/partners/qdrant/langchain_qdrant/fastembed_sparse_docs.md)
- **Methods**: `__init__`, `embed_documents`, `embed_query`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Sparse encoder implementation using FastEmbed.

Uses [FastEmbed](https://qdrant.github.io/fastembed/) for sparse text
embeddings.
For a list of available models, see [the Qdrant docs](https://qdrant.g
- **Line**: 14
- **Reference**: [libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py:14](../libs/partners/qdrant/langchain_qdrant/fastembed_sparse_docs.md)
- **Arguments**: `self`, `model_name`, `batch_size`, `cache_dir`, `threads`, `providers`, `parallel`

#### `embed_documents`

- **Type**: function
- **Description**: Function: embed_documents
- **Line**: 70
- **Reference**: [libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py:70](../libs/partners/qdrant/langchain_qdrant/fastembed_sparse_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Function: embed_query
- **Line**: 79
- **Reference**: [libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py:79](../libs/partners/qdrant/langchain_qdrant/fastembed_sparse_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `fastembed.SparseTextEmbedding`

- **Type**: import
- **Description**: Imported module or function: fastembed.SparseTextEmbedding

#### `langchain_qdrant.sparse_embeddings.SparseEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.sparse_embeddings.SparseEmbeddings

#### `langchain_qdrant.sparse_embeddings.SparseVector`

- **Type**: import
- **Description**: Imported module or function: langchain_qdrant.sparse_embeddings.SparseVector

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Batch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `FastEmbed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `ONNX`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Qdrant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Recommended`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Sparse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `SparseEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `SparseTextEmbedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `SparseVector`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `_batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `_model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `_parallel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `bm25`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `cache`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `cache_dir`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `cores`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `datasets`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `directory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `embed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `encoder`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `encoding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `examples`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `execution`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `fastembed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/fastembed_sparse.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
