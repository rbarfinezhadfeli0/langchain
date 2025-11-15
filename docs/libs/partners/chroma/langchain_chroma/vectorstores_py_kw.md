# Keywords: libs/partners/chroma/langchain_chroma/vectorstores.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/chroma/langchain_chroma/vectorstores.py`.

---

### Classs

#### `Chroma`

- **Type**: class
- **Description**: Chroma vector store integration.

Setup:
    Install `chromadb`, `langchain-chroma` packages:

    ```bash
    pip install -qU chromadb langchain-chroma
    ```

Key init args — indexing params:
    c
- **Line**: 155
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:155](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Methods**: `__init__`, `__ensure_collection`, `_collection`, `embeddings`, `__query_collection`, `encode_image`, `fork`, `add_images`, `add_texts`, `similarity_search`

### Functions

#### `__ensure_collection`

- **Type**: function
- **Description**: Ensure that the collection exists or create it.
- **Line**: 422
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:422](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `self`

#### `__init__`

- **Type**: function
- **Description**: Initialize with a Chroma client.

Args:
    collection_name: Name of the collection to create.
    embedding_function: Embedding class object. Used to embed texts.
    persist_directory: Directory to 
- **Line**: 302
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:302](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `self`, `collection_name`, `embedding_function`, `persist_directory`, `host`, `port`, `headers`, `chroma_cloud_api_key`, `tenant`, `database`, `client_settings`, `collection_metadata`, `collection_configuration`, `client`, `relevance_score_fn`, `create_collection_if_not_exists`

#### `__query_collection`

- **Type**: function
- **Description**: Query the chroma collection.

Args:
    query_texts: List of query texts.
    query_embeddings: List of query embeddings.
    n_results: Number of results to return.
    where: dict used to filter res
- **Line**: 450
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:450](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `self`, `query_texts`, `query_embeddings`, `n_results`, `where`, `where_document`

#### `_collection`

- **Type**: function
- **Description**: Returns the underlying Chroma collection or throws an exception.
- **Line**: 432
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:432](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `self`

#### `_results_to_docs`

- **Type**: function
- **Description**: Function: _results_to_docs
- **Line**: 35
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:35](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `results`

#### `_results_to_docs_and_scores`

- **Type**: function
- **Description**: Function: _results_to_docs_and_scores
- **Line**: 39
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:39](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `results`

#### `_results_to_docs_and_vectors`

- **Type**: function
- **Description**: Convert ChromaDB results to documents and vectors, filtering out None content.
- **Line**: 58
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:58](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `results`

#### `_select_relevance_score_fn`

- **Type**: function
- **Description**: Select the relevance score function based on collections distance metric.

The most similar documents will have the lowest relevance score. Default
relevance score function is Euclidean distance. Dist
- **Line**: 858
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:858](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `self`

#### `add_images`

- **Type**: function
- **Description**: Run more images through the embeddings and add to the `VectorStore`.

Args:
    uris: File path to the image.
    metadatas: Optional list of metadatas.
            When querying, you can filter on th
- **Line**: 509
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:509](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `self`, `uris`, `metadatas`, `ids`

#### `add_texts`

- **Type**: function
- **Description**: Run more texts through the embeddings and add to the `VectorStore`.

Args:
    texts: Texts to add to the `VectorStore`.
    metadatas: Optional list of metadatas.
            When querying, you can f
- **Line**: 597
- **Reference**: [libs/partners/chroma/langchain_chroma/vectorstores.py:597](../libs/partners/chroma/langchain_chroma/vectorstores_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`, `ids`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

#### `chromadb`

- **Type**: import
- **Description**: Imported module or function: chromadb

#### `chromadb.Settings`

- **Type**: import
- **Description**: Imported module or function: chromadb.Settings

#### `chromadb.api.CreateCollectionConfiguration`

- **Type**: import
- **Description**: Imported module or function: chromadb.api.CreateCollectionConfiguration

#### `chromadb.api.types.Where`

- **Type**: import
- **Description**: Imported module or function: chromadb.api.types.Where

#### `chromadb.api.types.WhereDocument`

- **Type**: import
- **Description**: Imported module or function: chromadb.api.types.WhereDocument

#### `chromadb.config`

- **Type**: import
- **Description**: Imported module or function: chromadb.config

#### `chromadb.utils.batch_utils.create_batches`

- **Type**: import
- **Description**: Imported module or function: chromadb.utils.batch_utils.create_batches

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Access`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Assuming`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `ChromaDB`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `ClientAPI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Cloud`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `CloudClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Collection`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Connection`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Consider`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `CreateCollectionConfiguration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Database`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Delete`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Directory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Documentation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Euclidean`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Fewer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `File`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Fork`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Gets`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `HTTP`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `Hostname`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py

#### `HttpClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/chroma/langchain_chroma/vectorstores.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
