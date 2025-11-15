# Keywords: libs/core/langchain_core/vectorstores/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/vectorstores/base.py`.

---

### Classs

#### `VectorStore`

- **Type**: class
- **Description**: Interface for vector store.
- **Line**: 43
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:43](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Methods**: `add_texts`, `embeddings`, `delete`, `get_by_ids`, `add_documents`, `search`, `similarity_search`, `_euclidean_relevance_score_fn`, `_cosine_relevance_score_fn`, `_max_inner_product_relevance_score_fn`

#### `VectorStoreRetriever`

- **Type**: class
- **Description**: Base Retriever class for VectorStore.
- **Line**: 955
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:955](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Methods**: `validate_search_type`, `_get_ls_params`, `_get_relevant_documents`, `add_documents`

### Functions

#### `_cosine_relevance_score_fn`

- **Type**: function
- **Description**: Normalize the distance to a score on a scale [0, 1].
- **Line**: 388
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:388](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `distance`

#### `_euclidean_relevance_score_fn`

- **Type**: function
- **Description**: Return a similarity score on a scale [0, 1].
- **Line**: 373
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:373](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `distance`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 1006
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:1006](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 1027
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:1027](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`, `query`

#### `_get_retriever_tags`

- **Type**: function
- **Description**: Get tags for retriever.
- **Line**: 891
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:891](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`

#### `_max_inner_product_relevance_score_fn`

- **Type**: function
- **Description**: Normalize the distance to a score on a scale [0, 1].
- **Line**: 393
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:393](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `distance`

#### `_select_relevance_score_fn`

- **Type**: function
- **Description**: The 'correct' relevance function.

may differ depending on a few things, including:

- the distance / similarity metric used by the VectorStore
- the scale of your embeddings (OpenAI's are unit normed
- **Line**: 400
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:400](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`

#### `_similarity_search_with_relevance_scores`

- **Type**: function
- **Description**: Default similarity search with relevance scores.

Modify if necessary in subclass.
Return docs and relevance scores in the range `[0, 1]`.

`0` is dissimilar, `1` is most similar.

Args:
    query: In
- **Line**: 447
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:447](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`, `query`, `k`

#### `add_documents`

- **Type**: function
- **Description**: Add documents to the `VectorStore`.

Args:
    documents: Documents to add to the `VectorStore`.
    **kwargs: Other keyword arguments that subclasses might use.

Returns:
    List of IDs of the added
- **Line**: 1074
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:1074](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`, `documents`

#### `add_texts`

- **Type**: function
- **Description**: Run more texts through the embeddings and add to the `VectorStore`.

Args:
    texts: Iterable of strings to add to the `VectorStore`.
    metadatas: Optional list of metadatas associated with the tex
- **Line**: 46
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:46](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`

#### `as_retriever`

- **Type**: function
- **Description**: Return `VectorStoreRetriever` initialized from this `VectorStore`.

Args:
    **kwargs: Keyword arguments to pass to the search function.
        Can include:

        * `search_type`: Defines the typ
- **Line**: 898
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:898](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`

#### `delete`

- **Type**: function
- **Description**: Delete by vector ID or other criteria.

Args:
    ids: List of IDs to delete. If `None`, delete all.
    **kwargs: Other keyword arguments that subclasses might use.

Returns:
    `True` if deletion i
- **Line**: 107
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:107](../libs/core/langchain_core/vectorstores/base_docs.md)
- **Arguments**: `self`, `ids`

#### `embeddings`

- **Type**: function
- **Description**: Access the query embedding object if available.
- **Line**: 99
- **Reference**: [libs/core/langchain_core/vectorstores/base.py:99](../libs/core/langchain_core/vectorstores/base_docs.md)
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

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Collection`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Collection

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

#### `Above`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Access`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Amount`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `ClassVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Collection`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Defines`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Diversity`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Euclidean`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Fewer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Implementations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `LangSmithRetrieverParams`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Many`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Maximal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Minimum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Modify`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Normalize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/vectorstores/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
