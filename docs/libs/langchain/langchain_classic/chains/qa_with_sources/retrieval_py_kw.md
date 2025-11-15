# Keywords: libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py`.

---

### Classs

#### `RetrievalQAWithSourcesChain`

- **Type**: class
- **Description**: Question-answering with sources over an index.
- **Line**: 17
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py:17](../libs/langchain/langchain_classic/chains/qa_with_sources/retrieval_docs.md)
- **Methods**: `_reduce_tokens_below_limit`, `_get_docs`, `_chain_type`

### Functions

#### `_chain_type`

- **Type**: function
- **Description**: Return the chain type.
- **Line**: 73
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py:73](../libs/langchain/langchain_classic/chains/qa_with_sources/retrieval_docs.md)
- **Arguments**: `self`

#### `_get_docs`

- **Type**: function
- **Description**: Function: _get_docs
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py:46](../libs/langchain/langchain_classic/chains/qa_with_sources/retrieval_docs.md)
- **Arguments**: `self`, `inputs`

#### `_reduce_tokens_below_limit`

- **Type**: function
- **Description**: Function: _reduce_tokens_below_limit
- **Line**: 28
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py:28](../libs/langchain/langchain_classic/chains/qa_with_sources/retrieval_docs.md)
- **Arguments**: `self`, `docs`

### Imports

#### `langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain

#### `langchain_classic.chains.qa_with_sources.base.BaseQAWithSourcesChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.base.BaseQAWithSourcesChain

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `BaseQAWithSourcesChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `Index`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `Reduce`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `Restrict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `SLF001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `StuffDocumentChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `_aget_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `_get_num_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `combine_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `combine_documents_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `connect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `enforced`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `exclude`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `get_child`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `index`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `limit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py

#### `llm_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/retrieval.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
