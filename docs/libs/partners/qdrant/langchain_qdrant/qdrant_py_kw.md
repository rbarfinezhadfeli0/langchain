# Keywords: libs/partners/qdrant/langchain_qdrant/qdrant.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/langchain_qdrant/qdrant.py`.

---

### Classs

#### `QdrantVectorStore`

- **Type**: class
- **Description**: Qdrant vector store integration.

Setup:
    Install `langchain-qdrant` package.

    ```bash
    pip install -qU langchain-qdrant
    ```

Key init args — indexing params:
    collection_name:
      
- **Line**: 36
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:36](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Methods**: `__init__`, `client`, `embeddings`, `_get_retriever_tags`, `_require_embeddings`, `sparse_embeddings`, `from_texts`, `from_existing_collection`, `add_texts`, `similarity_search`

#### `QdrantVectorStoreError`

- **Type**: class
- **Description**: `QdrantVectorStore` related exceptions.
- **Line**: 24
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:24](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Methods**: 

#### `RetrievalMode`

- **Type**: class
- **Description**: Modes for retrieving vectors from Qdrant.
- **Line**: 28
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:28](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize a new instance of `QdrantVectorStore`.

```python
qdrant = Qdrant(
    client=client,
    collection_name="my-collection",
    embedding=OpenAIEmbeddings(),
    retrieval_mode=RetrievalMode
- **Line**: 210
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:210](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`, `client`, `collection_name`, `embedding`, `retrieval_mode`, `vector_name`, `content_payload_key`, `metadata_payload_key`, `distance`, `sparse_embedding`, `sparse_vector_name`, `validate_embeddings`, `validate_collection_config`

#### `_build_payloads`

- **Type**: function
- **Description**: Function: _build_payloads
- **Line**: 1074
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1074](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `texts`, `metadatas`, `content_payload_key`, `metadata_payload_key`

#### `_build_vectors`

- **Type**: function
- **Description**: Function: _build_vectors
- **Line**: 1098
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1098](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`, `texts`

#### `_cosine_relevance_score_fn`

- **Type**: function
- **Description**: Normalize the distance to a score on a scale `[0, 1]`.
- **Line**: 1000
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1000](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `distance`

#### `_document_from_point`

- **Type**: function
- **Description**: Function: _document_from_point
- **Line**: 1023
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1023](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `cls`, `scored_point`, `collection_name`, `content_payload_key`, `metadata_payload_key`

#### `_generate_batches`

- **Type**: function
- **Description**: Function: _generate_batches
- **Line**: 1038
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1038](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`, `ids`, `batch_size`

#### `_get_retriever_tags`

- **Type**: function
- **Description**: Get tags for retriever.

Override the base class method to handle SPARSE mode where embeddings can be
None. In SPARSE mode, embeddings is None, so we don't include embeddings class
name in tags. In DE
- **Line**: 282
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:282](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`

#### `_require_embeddings`

- **Type**: function
- **Description**: Require embeddings for operations that need them.

Args:
    operation: Description of the operation requiring embeddings.

Returns:
    The embeddings instance.

Raises:
    ValueError: If embeddings
- **Line**: 302
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:302](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`, `operation`

#### `_select_relevance_score_fn`

- **Type**: function
- **Description**: Your "correct" relevance function may differ depending on a few things.

Including:
- The distance / similarity metric used by the VectorStore
- The scale of your embeddings (OpenAI's are unit normed.
- **Line**: 1004
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1004](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`

#### `_validate_collection_config`

- **Type**: function
- **Description**: Function: _validate_collection_config
- **Line**: 1150
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1150](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `cls`, `client`, `collection_name`, `retrieval_mode`, `vector_name`, `sparse_vector_name`, `distance`, `embedding`

#### `_validate_collection_for_dense`

- **Type**: function
- **Description**: Function: _validate_collection_for_dense
- **Line**: 1179
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1179](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `cls`, `client`, `collection_name`, `vector_name`, `distance`, `dense_embeddings`

#### `_validate_collection_for_sparse`

- **Type**: function
- **Description**: Function: _validate_collection_for_sparse
- **Line**: 1252
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1252](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `cls`, `client`, `collection_name`, `sparse_vector_name`

#### `_validate_embeddings`

- **Type**: function
- **Description**: Function: _validate_embeddings
- **Line**: 1274
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:1274](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `cls`, `retrieval_mode`, `embedding`, `sparse_embedding`

#### `add_texts`

- **Type**: function
- **Description**: Add texts with embeddings to the `VectorStore`.

Returns:
    List of ids from adding the texts into the `VectorStore`.
- **Line**: 495
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:495](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`, `ids`, `batch_size`

#### `client`

- **Type**: function
- **Description**: Get the Qdrant client instance that is being used.

Returns:
    QdrantClient: An instance of `QdrantClient`.
- **Line**: 263
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:263](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`

#### `construct_instance`

- **Type**: function
- **Description**: Function: construct_instance
- **Line**: 891
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:891](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `cls`, `embedding`, `retrieval_mode`, `sparse_embedding`, `client_options`, `collection_name`, `distance`, `content_payload_key`, `metadata_payload_key`, `vector_name`, `sparse_vector_name`, `force_recreate`, `collection_create_options`, `vector_params`, `sparse_vector_params`, `validate_embeddings`, `validate_collection_config`

#### `delete`

- **Type**: function
- **Description**: Delete documents by their ids.

Args:
    ids: List of ids to delete.
    **kwargs: Other keyword arguments that subclasses might use.

Returns:
    True if deletion is successful, `False` otherwise.
- **Line**: 856
- **Reference**: [libs/partners/qdrant/langchain_qdrant/qdrant.py:856](../libs/partners/qdrant/langchain_qdrant/qdrant_docs.md)
- **Arguments**: `self`, `ids`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Adds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `COMPLETED`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `COSINE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Case`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `DENSE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `EUCLID`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Existing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `FastEmbedSparse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `FieldCondition`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Fusion`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `FusionQuery`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `HYBRID`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Including`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Many`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `MatchValue`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Maximal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Mismatched`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Modes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py

#### `NearestQuery`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/qdrant.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
