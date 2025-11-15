# Keywords: libs/partners/mistralai/langchain_mistralai/embeddings.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/mistralai/langchain_mistralai/embeddings.py`.

---

### Classs

#### `DummyTokenizer`

- **Type**: class
- **Description**: Dummy tokenizer for when tokenizer cannot be accessed (e.g., via Huggingface).
- **Line**: 32
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:32](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Methods**: `encode_batch`

#### `MistralAIEmbeddings`

- **Type**: class
- **Description**: MistralAI embedding model integration.

Setup:
    Install `langchain_mistralai` and set environment variable
    `MISTRAL_API_KEY`.

    ```bash
    pip install -U langchain_mistralai
    export MIST
- **Line**: 40
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:40](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Methods**: `validate_environment`, `_get_batches`, `_retry`, `embed_documents`, `embed_query`

### Functions

#### `_embed_batch`

- **Type**: function
- **Description**: Function: _embed_batch
- **Line**: 249
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:249](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Arguments**: `batch`

#### `_get_batches`

- **Type**: function
- **Description**: Split list of texts into batches of less than 16k tokens for Mistral API.
- **Line**: 200
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:200](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Arguments**: `self`, `texts`

#### `_retry`

- **Type**: function
- **Description**: Function: _retry
- **Line**: 223
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:223](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Arguments**: `self`, `func`

#### `embed_documents`

- **Type**: function
- **Description**: Embed a list of document texts.

Args:
    texts: The list of texts to embed.

Returns:
    List of embeddings, one for each text.
- **Line**: 235
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:235](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Embed a single query text.

Args:
    text: The text to embed.

Returns:
    Embedding for the text.
- **Line**: 307
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:307](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Arguments**: `self`, `text`

#### `encode_batch`

- **Type**: function
- **Description**: Function: encode_batch
- **Line**: 36
- **Reference**: [libs/partners/mistralai/langchain_mistralai/embeddings.py:36](../libs/partners/mistralai/langchain_mistralai/embeddings_docs.md)
- **Arguments**: `texts`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `httpx`

- **Type**: import
- **Description**: Imported module or function: httpx

#### `httpx.Response`

- **Type**: import
- **Description**: Imported module or function: httpx.Response

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.utils.secret_from_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.secret_from_env

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `Accept`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `AsyncClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Authorization`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Bearer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Dummy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Embed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Falling`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `GatedRepoError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `HTTPStatusError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Huggingface`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Mistral`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `MistralAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Mixtral`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `OSError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Setup`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `TimeoutException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Tokenizer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `__module_name__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/mistralai/langchain_mistralai/embeddings.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
