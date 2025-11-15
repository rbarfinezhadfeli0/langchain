# Keywords: libs/partners/nomic/langchain_nomic/embeddings.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/nomic/langchain_nomic/embeddings.py`.

---

### Classs

#### `NomicEmbeddings`

- **Type**: class
- **Description**: `NomicEmbeddings` embedding model.

Example:
    ```python
    from langchain_nomic import NomicEmbeddings

    model = NomicEmbeddings()
    ```
- **Line**: 13
- **Reference**: [libs/partners/nomic/langchain_nomic/embeddings.py:13](../libs/partners/nomic/langchain_nomic/embeddings_docs.md)
- **Methods**: `__init__`, `__init__`, `__init__`, `__init__`, `embed`, `embed_documents`, `embed_query`, `embed_image`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize `NomicEmbeddings` model.

Args:
    model: Model name
    nomic_api_key: Optionally, set the Nomic API key. Uses the `NOMIC_API_KEY`
        environment variable by default.
    dimensional
- **Line**: 56
- **Reference**: [libs/partners/nomic/langchain_nomic/embeddings.py:56](../libs/partners/nomic/langchain_nomic/embeddings_docs.md)
- **Arguments**: `self`

#### `embed`

- **Type**: function
- **Description**: Embed texts.

Args:
    texts: List of texts to embed
    task_type: The task type to use when embedding. One of `'search_query'`,
        `'search_document'`, `'classification'`, `'clustering'`
- **Line**: 97
- **Reference**: [libs/partners/nomic/langchain_nomic/embeddings.py:97](../libs/partners/nomic/langchain_nomic/embeddings_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_documents`

- **Type**: function
- **Description**: Embed search docs.

Args:
    texts: List of texts to embed as documents
- **Line**: 116
- **Reference**: [libs/partners/nomic/langchain_nomic/embeddings.py:116](../libs/partners/nomic/langchain_nomic/embeddings_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_image`

- **Type**: function
- **Description**: Embed images.

Args:
    uris: List of image URIs to embed
- **Line**: 140
- **Reference**: [libs/partners/nomic/langchain_nomic/embeddings.py:140](../libs/partners/nomic/langchain_nomic/embeddings_docs.md)
- **Arguments**: `self`, `uris`

#### `embed_query`

- **Type**: function
- **Description**: Embed query text.

Args:
    text: Query text
- **Line**: 128
- **Reference**: [libs/partners/nomic/langchain_nomic/embeddings.py:128](../libs/partners/nomic/langchain_nomic/embeddings_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `nomic`

- **Type**: import
- **Description**: Imported module or function: nomic

#### `nomic.embed`

- **Type**: import
- **Description**: Imported module or function: nomic.embed

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.overload`

- **Type**: import
- **Description**: Imported module or function: typing.overload

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Choices`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Embed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Embed4All`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `GPT4All`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Matryoshka`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Nomic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Optionally`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Typically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `URIs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `_api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `automatic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `capable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `classification`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `clustering`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `device`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `dimension`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `dimensionality`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `docstring`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `dynamic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `environ`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `full`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `generate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `image`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `images`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/nomic/langchain_nomic/embeddings.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
