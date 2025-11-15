# Keywords: libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py`.

---

### Classs

#### `CohereRerank`

- **Type**: class
- **Description**: Document compressor that uses `Cohere Rerank API`.
- **Line**: 20
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py:20](../libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank_docs.md)
- **Methods**: `validate_environment`, `rerank`, `compress_documents`

### Functions

#### `compress_documents`

- **Type**: function
- **Description**: Compress documents using Cohere's rerank API.

Args:
    documents: A sequence of documents to compress.
    query: The query to use for compressing the documents.
    callbacks: Callbacks to run duri
- **Line**: 102
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py:102](../libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank_docs.md)
- **Arguments**: `self`, `documents`, `query`, `callbacks`

#### `rerank`

- **Type**: function
- **Description**: Returns an ordered list of documents ordered by their relevance to the provided query.

Args:
    query: The query to use for reranking.
    documents: A sequence of documents to rerank.
    model: Th
- **Line**: 62
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py:62](../libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank_docs.md)
- **Arguments**: `self`, `documents`, `query`

#### `validate_environment`

- **Type**: function
- **Description**: Validate that api key and python package exists in environment.
- **Line**: 42
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py:42](../libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `cohere`

- **Type**: import
- **Description**: Imported module or function: cohere

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `copy.deepcopy`

- **Type**: import
- **Description**: Imported module or function: copy.deepcopy

#### `langchain_core._api.deprecation.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecation.deprecated

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.BaseDocumentCompressor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.BaseDocumentCompressor

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.utils.get_from_dict_or_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.get_from_dict_or_env

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `BaseDocumentCompressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Cohere`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Compress`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Identifier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Rerank`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `alternative_import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `application`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `client_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `cohere_api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `compress`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `compressed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `compressing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `compression`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `compressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `copy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `deepcopy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py

#### `deprecation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cohere_rerank.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
