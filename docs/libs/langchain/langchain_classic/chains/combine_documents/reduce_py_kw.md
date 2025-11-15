# Keywords: libs/langchain/langchain_classic/chains/combine_documents/reduce.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/combine_documents/reduce.py`.

---

### Classs

#### `AsyncCombineDocsProtocol`

- **Type**: class
- **Description**: Interface for the combine_docs method.
- **Line**: 23
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:23](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Methods**: 

#### `CombineDocsProtocol`

- **Type**: class
- **Description**: Interface for the combine_docs method.
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:16](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Methods**: `__call__`

#### `ReduceDocumentsChain`

- **Type**: class
- **Description**: Combine documents by recursively reducing them.

This involves

- `combine_documents_chain`
- `collapse_documents_chain`

`combine_documents_chain` is ALWAYS provided. This is final chain that is call
- **Line**: 140
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:140](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Methods**: `_collapse_chain`, `combine_docs`, `_collapse`, `_chain_type`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Interface for the combine_docs method.
- **Line**: 19
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:19](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Arguments**: `self`, `docs`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 388
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:388](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Arguments**: `self`

#### `_collapse`

- **Type**: function
- **Description**: Function: _collapse
- **Line**: 309
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:309](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Arguments**: `self`, `docs`, `token_max`, `callbacks`

#### `_collapse_chain`

- **Type**: function
- **Description**: Function: _collapse_chain
- **Line**: 236
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:236](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Arguments**: `self`

#### `_collapse_docs_func`

- **Type**: function
- **Description**: Function: _collapse_docs_func
- **Line**: 320
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:320](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Arguments**: `docs`

#### `collapse_docs`

- **Type**: function
- **Description**: Execute a collapse function on a set of documents and merge their metadatas.

Args:
    docs: A list of `Document` objects to combine.
    combine_document_func: A function that takes in a list of `Do
- **Line**: 67
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:67](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Arguments**: `docs`, `combine_document_func`

#### `combine_docs`

- **Type**: function
- **Description**: Combine multiple documents recursively.

Args:
    docs: List of documents to combine, assumed that each one is less than
        `token_max`.
    token_max: Recursively creates groups of documents le
- **Line**: 241
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/reduce.py:241](../libs/langchain/langchain_classic/chains/combine_documents/reduce_docs.md)
- **Arguments**: `self`, `docs`, `token_max`, `callbacks`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

### Identifiers

#### `ALWAYS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `BEFORE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Collapse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Exceed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Recursively`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Specifically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `Summarize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `_acollapse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `_num_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `_sub_result_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `_token_max`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `acollapse_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `acombine_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `aimed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/reduce.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
