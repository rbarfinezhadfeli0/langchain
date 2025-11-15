# Keywords: libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py`.

---

### Classs

#### `CrossEncoderReranker`

- **Type**: class
- **Description**: Document compressor that uses CrossEncoder for reranking.
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py:16](../libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank_docs.md)
- **Methods**: `compress_documents`

### Functions

#### `compress_documents`

- **Type**: function
- **Description**: Rerank documents using CrossEncoder.

Args:
    documents: A sequence of documents to compress.
    query: The query to use for compressing the documents.
    callbacks: Callbacks to run during the co
- **Line**: 31
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py:31](../libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank_docs.md)
- **Arguments**: `self`, `documents`, `query`, `callbacks`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.retrievers.document_compressors.cross_encoder.BaseCrossEncoder`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.retrievers.document_compressors.cross_encoder.BaseCrossEncoder

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.BaseDocumentCompressor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.BaseDocumentCompressor

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `operator`

- **Type**: import
- **Description**: Imported module or function: operator

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `BaseCrossEncoder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `BaseDocumentCompressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `CrossEncoder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `Rerank`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `compress`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `compressed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `compressing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `compression`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `compressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `cross_encoder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `docs_with_scores`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `document_compressors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `during`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `forbid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `itemgetter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `model_config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `page_content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `process`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `reranking`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `retrievers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder_rerank.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
