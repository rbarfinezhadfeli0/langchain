# Keywords: libs/core/langchain_core/runnables/retry.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/retry.py`.

---

### Classs

#### `ExponentialJitterParams`

- **Type**: class
- **Description**: Parameters for `tenacity.wait_exponential_jitter`.
- **Line**: 35
- **Reference**: [libs/core/langchain_core/runnables/retry.py:35](../libs/core/langchain_core/runnables/retry_docs.md)
- **Methods**: 

#### `RunnableRetry`

- **Type**: class
- **Description**: Retry a Runnable if it fails.

RunnableRetry can be used to add retry logic to any object
that subclasses the base Runnable.

Such retries are especially useful for network calls that may fail
due to 
- **Line**: 48
- **Reference**: [libs/core/langchain_core/runnables/retry.py:48](../libs/core/langchain_core/runnables/retry_docs.md)
- **Methods**: `_kwargs_retrying`, `_sync_retrying`, `_async_retrying`, `_patch_config`, `_patch_config_list`, `_invoke`, `invoke`, `_batch`, `batch`

### Functions

#### `_async_retrying`

- **Type**: function
- **Description**: Function: _async_retrying
- **Line**: 155
- **Reference**: [libs/core/langchain_core/runnables/retry.py:155](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`

#### `_batch`

- **Type**: function
- **Description**: Function: _batch
- **Line**: 227
- **Reference**: [libs/core/langchain_core/runnables/retry.py:227](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`, `config`

#### `_invoke`

- **Type**: function
- **Description**: Function: _invoke
- **Line**: 179
- **Reference**: [libs/core/langchain_core/runnables/retry.py:179](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`, `input_`, `run_manager`, `config`

#### `_kwargs_retrying`

- **Type**: function
- **Description**: Function: _kwargs_retrying
- **Line**: 136
- **Reference**: [libs/core/langchain_core/runnables/retry.py:136](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`

#### `_patch_config`

- **Type**: function
- **Description**: Function: _patch_config
- **Line**: 159
- **Reference**: [libs/core/langchain_core/runnables/retry.py:159](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `config`, `run_manager`, `retry_state`

#### `_patch_config_list`

- **Type**: function
- **Description**: Function: _patch_config_list
- **Line**: 168
- **Reference**: [libs/core/langchain_core/runnables/retry.py:168](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`, `config`, `run_manager`, `retry_state`

#### `_sync_retrying`

- **Type**: function
- **Description**: Function: _sync_retrying
- **Line**: 152
- **Reference**: [libs/core/langchain_core/runnables/retry.py:152](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`

#### `batch`

- **Type**: function
- **Description**: Function: batch
- **Line**: 291
- **Reference**: [libs/core/langchain_core/runnables/retry.py:291](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`, `inputs`, `config`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 198
- **Reference**: [libs/core/langchain_core/runnables/retry.py:198](../libs/core/langchain_core/runnables/retry_docs.md)
- **Arguments**: `self`, `input`, `config`

### Imports

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.manager.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForChainRun

#### `langchain_core.runnables.base.RunnableBindingBase`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableBindingBase

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `langchain_core.runnables.config.patch_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.patch_config

#### `langchain_core.runnables.utils.Input`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Input

#### `langchain_core.runnables.utils.Output`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Output

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `AsyncRetrying`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Good`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Initial`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Invoking`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Many`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Namely`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Random`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Register`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Requests`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Retry`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `RetryCallState`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `RetryError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Retrying`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `RunnableBinding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `RunnableBindingBase`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Such`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `_abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `_abatch_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `_acall_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `_ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `_batch_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py

#### `_call_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/retry.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
