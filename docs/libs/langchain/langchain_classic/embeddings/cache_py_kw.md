# Keywords: libs/langchain/langchain_classic/embeddings/cache.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/embeddings/cache.py`.

---

### Classs

#### `CacheBackedEmbeddings`

- **Type**: class
- **Description**: Interface for caching results from embedding models.

The interface allows works with any store that implements
the abstract store interface accepting keys of type str and values of list of
floats.

I
- **Line**: 108
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:108](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Methods**: `__init__`, `embed_documents`, `embed_query`, `from_bytes_store`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the embedder.

Args:
    underlying_embeddings: the embedder to use for computing embeddings.
    document_embedding_store: The store to use for caching document embeddings.
    batch_size:
- **Line**: 142
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:142](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `self`, `underlying_embeddings`, `document_embedding_store`

#### `_key_encoder`

- **Type**: function
- **Description**: Encode a key using the specified algorithm.
- **Line**: 60
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:60](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `key`

#### `_make_default_key_encoder`

- **Type**: function
- **Description**: Create a default key encoder function.

Args:
    namespace: Prefix that segregates keys from different embedding models.
    algorithm:
       * `'sha1'` - fast but not collision-resistant
       * `
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:43](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `namespace`, `algorithm`

#### `_sha1_hash_to_uuid`

- **Type**: function
- **Description**: Return a UUID derived from *text* using SHA-1 (deterministic).

Deterministic and fast, **but not collision-resistant**.

A malicious attacker could try to create two different texts that hash to the 
- **Line**: 28
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:28](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `text`

#### `_value_deserializer`

- **Type**: function
- **Description**: Deserialize a value.
- **Line**: 81
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:81](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `serialized_value`

#### `_value_serializer`

- **Type**: function
- **Description**: Serialize a value.
- **Line**: 76
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:76](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `value`

#### `_warn_about_sha1_encoder`

- **Type**: function
- **Description**: Emit a one-time warning about SHA-1 collision weaknesses.
- **Line**: 90
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:90](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: 

#### `embed_documents`

- **Type**: function
- **Description**: Embed a list of texts.

The method first checks the cache for the embeddings.
If the embeddings are not found, the method uses the underlying embedder
to embed the documents and stores the results in 
- **Line**: 165
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:165](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Embed query text.

By default, this method does not cache queries. To enable caching, set the
`cache_query` parameter to `True` when initializing the embedder.

Args:
    text: The text to embed.

Ret
- **Line**: 241
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:241](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `self`, `text`

#### `from_bytes_store`

- **Type**: function
- **Description**: On-ramp that adds the necessary serialization and encoding to the store.

Args:
    underlying_embeddings: The embedder to use for embedding.
    document_embedding_cache: The cache to use for storing
- **Line**: 288
- **Reference**: [libs/langchain/langchain_classic/embeddings/cache.py:288](../libs/langchain/langchain_classic/embeddings/cache_docs.md)
- **Arguments**: `cls`, `underlying_embeddings`, `document_embedding_cache`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `hashlib`

- **Type**: import
- **Description**: Imported module or function: hashlib

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.storage.encoder_backed.EncoderBackedStore`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.storage.encoder_backed.EncoderBackedStore

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.stores.BaseStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.stores.BaseStore

#### `langchain_core.stores.ByteStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.stores.ByteStore

#### `langchain_core.utils.iter.batch_iterate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.iter.batch_iterate

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `BLAKE2`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `BaseStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `ByteStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Deserialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Deterministic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Embed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Emit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Encode`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `EncoderBackedStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `LocalFileStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Nones`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `PLW0603`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Serialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `UserWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `Using`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `While`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `_warned_about_sha1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `acceptable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `accepting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `adds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py

#### `aembed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/embeddings/cache.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
