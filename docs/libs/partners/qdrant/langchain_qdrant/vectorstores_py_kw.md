# Keywords: libs/partners/qdrant/langchain_qdrant/vectorstores.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/qdrant/langchain_qdrant/vectorstores.py`.

---

### Classs

#### `Qdrant`

- **Type**: class
- **Description**: `Qdrant` vector store.

```python
from qdrant_client import QdrantClient
from langchain_qdrant import Qdrant

client = QdrantClient()
collection_name = "MyCollection"
qdrant = Qdrant(client, collectio
- **Line**: 60
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:60](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Methods**: `__init__`, `embeddings`, `add_texts`, `similarity_search`, `similarity_search_with_score`, `similarity_search_by_vector`, `similarity_search_with_score_by_vector`, `max_marginal_relevance_search`, `max_marginal_relevance_search_by_vector`, `max_marginal_relevance_search_with_score_by_vector`

#### `QdrantException`

- **Type**: class
- **Description**: `Qdrant` related exceptions.
- **Line**: 31
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:31](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize with necessary components.
- **Line**: 77
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:77](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `client`, `collection_name`, `embeddings`, `content_payload_key`, `metadata_payload_key`, `distance_strategy`, `vector_name`, `async_client`, `embedding_function`

#### `_build_condition`

- **Type**: function
- **Description**: Function: _build_condition
- **Line**: 2059
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2059](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `key`, `value`

#### `_build_payloads`

- **Type**: function
- **Description**: Function: _build_payloads
- **Line**: 2018
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2018](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `cls`, `texts`, `metadatas`, `content_payload_key`, `metadata_payload_key`

#### `_cosine_relevance_score_fn`

- **Type**: function
- **Description**: Normalize the distance to a score on a scale [0, 1].
- **Line**: 1946
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:1946](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `distance`

#### `_document_from_scored_point`

- **Type**: function
- **Description**: Function: _document_from_scored_point
- **Line**: 2044
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2044](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `cls`, `scored_point`, `collection_name`, `content_payload_key`, `metadata_payload_key`

#### `_embed_query`

- **Type**: function
- **Description**: Embed query text.

Used to provide backward compatibility with `embedding_function` argument.

Args:
    query: Query text.

Returns:
    List of floats representing the query embedding.
- **Line**: 2095
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2095](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `query`

#### `_embed_texts`

- **Type**: function
- **Description**: Embed search texts.

Used to provide backward compatibility with `embedding_function` argument.

Args:
    texts: Iterable of texts to embed.

Returns:
    List of floats representing the texts embedd
- **Line**: 2137
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2137](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `texts`

#### `_generate_clients`

- **Type**: function
- **Description**: Function: _generate_clients
- **Line**: 2278
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2278](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `location`, `url`, `port`, `grpc_port`, `prefer_grpc`, `https`, `api_key`, `prefix`, `timeout`, `host`, `path`

#### `_generate_rest_batches`

- **Type**: function
- **Description**: Function: _generate_rest_batches
- **Line**: 2195
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2195](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`, `ids`, `batch_size`

#### `_qdrant_filter_from_dict`

- **Type**: function
- **Description**: Function: _qdrant_filter_from_dict
- **Line**: 2081
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:2081](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `filter_`

#### `_select_relevance_score_fn`

- **Type**: function
- **Description**: Your 'correct' relevance function may differ depending on a few things.

For example:
- The distance / similarity metric used by the VectorStore
- The scale of your embeddings (OpenAI's are unit norme
- **Line**: 1950
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:1950](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`

#### `_similarity_search_with_relevance_scores`

- **Type**: function
- **Description**: Return docs and relevance scores in the range `[0, 1]`.

`0` is dissimilar, `1` is most similar.

Args:
    query: input text
    k: Number of Documents to return.
    **kwargs: kwargs to be passed to
- **Line**: 1970
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:1970](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `query`, `k`

#### `add_texts`

- **Type**: function
- **Description**: Run more texts through the embeddings and add to the `VectorStore`.

Args:
    texts: Iterable of strings to add to the `VectorStore`.
    metadatas: Optional list of metadatas associated with the tex
- **Line**: 146
- **Reference**: [libs/partners/qdrant/langchain_qdrant/vectorstores.py:146](../libs/partners/qdrant/langchain_qdrant/vectorstores_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`, `ids`, `batch_size`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Adds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Ahead`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `AsyncGenerator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `AsyncQdrantClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `AsyncQdrantLocal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `COMPLETED`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `COSINE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Cloud`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Cosine`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Defines`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `DeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `DictFilter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `EUCLID`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Embed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Euclid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Existing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `FieldCondition`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Force`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `HNSW`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `HTTPS`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `Have`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py

#### `HnswConfigDiff`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/qdrant/langchain_qdrant/vectorstores.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
