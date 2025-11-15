# Keywords: libs/langchain/langchain_classic/retrievers/ensemble.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/ensemble.py`.

---

### Classs

#### `EnsembleRetriever`

- **Type**: class
- **Description**: Retriever that ensembles the multiple retrievers.

It uses a rank fusion.

Args:
    retrievers: A list of retrievers to ensemble.
    weights: A list of weights corresponding to the retrievers. Defau
- **Line**: 53
- **Reference**: [libs/langchain/langchain_classic/retrievers/ensemble.py:53](../libs/langchain/langchain_classic/retrievers/ensemble_docs.md)
- **Methods**: `config_specs`, `_set_weights`, `invoke`, `_get_relevant_documents`, `rank_fusion`, `weighted_reciprocal_rank`

### Functions

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Get the relevant documents for a given query.

Args:
    query: The query to search for.
    run_manager: The callback handler to use.

Returns:
    A list of reranked documents.
- **Line**: 166
- **Reference**: [libs/langchain/langchain_classic/retrievers/ensemble.py:166](../libs/langchain/langchain_classic/retrievers/ensemble_docs.md)
- **Arguments**: `self`, `query`

#### `_set_weights`

- **Type**: function
- **Description**: Function: _set_weights
- **Line**: 82
- **Reference**: [libs/langchain/langchain_classic/retrievers/ensemble.py:82](../libs/langchain/langchain_classic/retrievers/ensemble_docs.md)
- **Arguments**: `cls`, `values`

#### `config_specs`

- **Type**: function
- **Description**: List configurable fields for this runnable.
- **Line**: 74
- **Reference**: [libs/langchain/langchain_classic/retrievers/ensemble.py:74](../libs/langchain/langchain_classic/retrievers/ensemble_docs.md)
- **Arguments**: `self`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 89
- **Reference**: [libs/langchain/langchain_classic/retrievers/ensemble.py:89](../libs/langchain/langchain_classic/retrievers/ensemble_docs.md)
- **Arguments**: `self`, `input`, `config`

#### `rank_fusion`

- **Type**: function
- **Description**: Rank fusion.

Retrieve the results of the retrievers and use rank_fusion_func to get
the final result.

Args:
    query: The query to search for.
    run_manager: The callback handler to use.
    conf
- **Line**: 202
- **Reference**: [libs/langchain/langchain_classic/retrievers/ensemble.py:202](../libs/langchain/langchain_classic/retrievers/ensemble_docs.md)
- **Arguments**: `self`, `query`, `run_manager`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Hashable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Hashable

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.defaultdict`

- **Type**: import
- **Description**: Imported module or function: collections.defaultdict

#### `itertools.chain`

- **Type**: import
- **Description**: Imported module or function: itertools.chain

#### `langchain_core.callbacks.AsyncCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManager

#### `langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun

#### `langchain_core.callbacks.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManager

#### `langchain_core.callbacks.CallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForRetrieverRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `langchain_core.retrievers.RetrieverLike`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.RetrieverLike

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `langchain_core.runnables.config.ensure_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.ensure_config

#### `langchain_core.runnables.config.patch_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.patch_config

#### `langchain_core.runnables.utils.ConfigurableFieldSpec`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.ConfigurableFieldSpec

#### `langchain_core.runnables.utils.get_unique_config_specs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.get_unique_config_specs

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Associate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Duplicated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Enforce`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Ensemble`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Fusion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Hashable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Perform`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Rank`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Reciprocal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Retrieve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `RetrieverLike`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Unique`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Yield`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `_aget_relevant_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `added`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `aggregated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `all_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py

#### `arank_fusion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/ensemble.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
