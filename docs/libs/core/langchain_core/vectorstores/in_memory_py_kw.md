# Keywords: libs/core/langchain_core/vectorstores/in_memory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/vectorstores/in_memory.py`.

---

### Classs

#### `InMemoryVectorStore`

- **Type**: class
- **Description**: In-memory vector store implementation.

Uses a dictionary, and computes cosine similarity for search using numpy.

Setup:
    Install `langchain-core`.

    ```bash
    pip install -U langchain-core
 
- **Line**: 34
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:34](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Methods**: `__init__`, `embeddings`, `delete`, `add_documents`, `get_by_ids`, `_similarity_search_with_score_by_vector`, `similarity_search_with_score_by_vector`, `similarity_search_with_score`, `similarity_search_by_vector`, `similarity_search`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize with the given embedding function.

Args:
    embedding: embedding function to use.
- **Line**: 160
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:160](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`, `embedding`

#### `_similarity_search_with_score_by_vector`

- **Type**: function
- **Description**: Function: _similarity_search_with_score_by_vector
- **Line**: 290
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:290](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`, `embedding`, `k`, `filter`

#### `add_documents`

- **Type**: function
- **Description**: Function: add_documents
- **Line**: 187
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:187](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`, `documents`, `ids`

#### `delete`

- **Type**: function
- **Description**: Function: delete
- **Line**: 177
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:177](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`, `ids`

#### `dump`

- **Type**: function
- **Description**: Dump the vector store to a file.

Args:
    path: The path to dump the vector store to.
- **Line**: 536
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:536](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`, `path`

#### `embeddings`

- **Type**: function
- **Description**: Function: embeddings
- **Line**: 173
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:173](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`

#### `from_texts`

- **Type**: function
- **Description**: Function: from_texts
- **Line**: 487
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:487](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `cls`, `texts`, `embedding`, `metadatas`

#### `get_by_ids`

- **Type**: function
- **Description**: Get documents by their ids.

Args:
    ids: The IDs of the documents to get.

Returns:
    A list of `Document` objects.
- **Line**: 255
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:255](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: 

#### `load`

- **Type**: function
- **Description**: Load a vector store from a file.

Args:
    path: The path to load the vector store from.
    embedding: The embedding to use.
    **kwargs: Additional arguments to pass to the constructor.

Returns:

- **Line**: 516
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:516](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `cls`, `path`, `embedding`

#### `max_marginal_relevance_search`

- **Type**: function
- **Description**: Function: max_marginal_relevance_search
- **Line**: 450
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:450](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`, `query`, `k`, `fetch_k`, `lambda_mult`

#### `max_marginal_relevance_search_by_vector`

- **Type**: function
- **Description**: Function: max_marginal_relevance_search_by_vector
- **Line**: 418
- **Reference**: [libs/core/langchain_core/vectorstores/in_memory.py:418](../libs/core/langchain_core/vectorstores/in_memory_docs.md)
- **Arguments**: `self`, `embedding`, `k`, `fetch_k`, `lambda_mult`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.load.dumpd`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dumpd

#### `langchain_core.load.load`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.load

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `langchain_core.vectorstores.utils._cosine_similarity`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.utils._cosine_similarity

#### `langchain_core.vectorstores.utils.maximal_marginal_relevance`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.utils.maximal_marginal_relevance

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Assign`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Dump`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Inspect`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Setup`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `_cosine_similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `_filter_function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `aadd_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `aadd_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `add_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `adelete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `aembed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `aembed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `afrom_texts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `aget_by_ids`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `amax_marginal_relevance_search`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py

#### `argsort`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/in_memory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
