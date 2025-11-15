# Keywords: libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py`.

---

### Classs

#### `HuggingFaceEndpointEmbeddings`

- **Type**: class
- **Description**: HuggingFaceHub embedding models.

To use, you should have the `huggingface_hub` python package installed, and the
environment variable `HUGGINGFACEHUB_API_TOKEN` set with your API token, or pass
it as
- **Line**: 15
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py:15](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint_docs.md)
- **Methods**: `validate_environment`, `embed_documents`, `embed_query`

### Functions

#### `embed_documents`

- **Type**: function
- **Description**: Call out to HuggingFaceHub's embedding endpoint for embedding search docs.

Args:
    texts: The list of texts to embed.

Returns:
    List of embeddings, one for each text.
- **Line**: 115
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py:115](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Call out to HuggingFaceHub's embedding endpoint for embedding query text.

Args:
    text: The text to embed.

Returns:
    Embeddings for the text.
- **Line**: 150
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py:150](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint_docs.md)
- **Arguments**: `self`, `text`

#### `validate_environment`

- **Type**: function
- **Description**: Validate that api key and python package exists in environment.
- **Line**: 66
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py:66](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `huggingface_hub.AsyncInferenceClient`

- **Type**: import
- **Description**: Imported module or function: huggingface_hub.AsyncInferenceClient

#### `huggingface_hub.InferenceClient`

- **Type**: import
- **Description**: Imported module or function: huggingface_hub.InferenceClient

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.utils.from_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.from_env

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `AsyncInferenceClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `HuggingFaceHub`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Huggingfacehub`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Inference`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `InferenceClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Task`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Text`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `_model_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `aembed_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `aembed_query`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `affect`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `async_client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `backward`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `compatibility`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `currently`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py

#### `defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_endpoint.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
