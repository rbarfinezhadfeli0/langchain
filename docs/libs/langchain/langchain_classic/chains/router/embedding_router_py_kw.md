# Keywords: libs/langchain/langchain_classic/chains/router/embedding_router.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/router/embedding_router.py`.

---

### Classs

#### `EmbeddingRouterChain`

- **Type**: class
- **Description**: Chain that uses embeddings to route between options.
- **Line**: 19
- **Reference**: [libs/langchain/langchain_classic/chains/router/embedding_router.py:19](../libs/langchain/langchain_classic/chains/router/embedding_router_docs.md)
- **Methods**: `input_keys`, `_call`, `from_names_and_descriptions`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/chains/router/embedding_router.py:36](../libs/langchain/langchain_classic/chains/router/embedding_router_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `from_names_and_descriptions`

- **Type**: function
- **Description**: Convenience constructor.
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/chains/router/embedding_router.py:56](../libs/langchain/langchain_classic/chains/router/embedding_router_docs.md)
- **Arguments**: `cls`, `names_and_descriptions`, `vectorstore_cls`, `embeddings`

#### `input_keys`

- **Type**: function
- **Description**: Will be whatever keys the LLM chain prompt expects.
- **Line**: 31
- **Reference**: [libs/langchain/langchain_classic/chains/router/embedding_router.py:31](../libs/langchain/langchain_classic/chains/router/embedding_router_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.router.base.RouterChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.base.RouterChain

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `Convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `RouterChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `afrom_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `afrom_names_and_descriptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `asimilarity_search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `descriptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `destination`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `expects`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `extend`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `forbid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `from_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `join`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/embedding_router.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
