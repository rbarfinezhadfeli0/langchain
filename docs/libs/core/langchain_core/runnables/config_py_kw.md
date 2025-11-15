# Keywords: libs/core/langchain_core/runnables/config.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/config.py`.

---

### Classs

#### `ContextThreadPoolExecutor`

- **Type**: class
- **Description**: ThreadPoolExecutor that copies the context to the child thread.
- **Line**: 503
- **Reference**: [libs/core/langchain_core/runnables/config.py:503](../libs/core/langchain_core/runnables/config_docs.md)
- **Methods**: `submit`, `map`

#### `EmptyDict`

- **Type**: class
- **Description**: Empty dict type.
- **Line**: 45
- **Reference**: [libs/core/langchain_core/runnables/config.py:45](../libs/core/langchain_core/runnables/config_docs.md)
- **Methods**: 

#### `RunnableConfig`

- **Type**: class
- **Description**: Configuration for a Runnable.
- **Line**: 49
- **Reference**: [libs/core/langchain_core/runnables/config.py:49](../libs/core/langchain_core/runnables/config_docs.md)
- **Methods**: 

### Functions

#### `_set_config_context`

- **Type**: function
- **Description**: Set the child Runnable config + tracing context.

Args:
    config: The config to set.

Returns:
    The token to reset the config and the previous tracing context.
- **Line**: 128
- **Reference**: [libs/core/langchain_core/runnables/config.py:128](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `config`

#### `_wrapped_fn`

- **Type**: function
- **Description**: Function: _wrapped_fn
- **Line**: 545
- **Reference**: [libs/core/langchain_core/runnables/config.py:545](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: 

#### `acall_func_with_variable_args`

- **Type**: function
- **Description**: Async call function that may optionally accept a run_manager and/or config.

Args:
    func: The function to call.
    input: The input to the function.
    config: The config to pass to the function.
- **Line**: 431
- **Reference**: [libs/core/langchain_core/runnables/config.py:431](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `func`, `input`, `config`, `run_manager`

#### `call_func_with_variable_args`

- **Type**: function
- **Description**: Call function that may optionally accept a run_manager and/or config.

Args:
    func: The function to call.
    input: The input to the function.
    config: The config to pass to the function.
    r
- **Line**: 399
- **Reference**: [libs/core/langchain_core/runnables/config.py:399](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `func`, `input`, `config`, `run_manager`

#### `ensure_config`

- **Type**: function
- **Description**: Ensure that a config is a dict with all keys present.

Args:
    config: The config to ensure.

Returns:
    The ensured config.
- **Line**: 192
- **Reference**: [libs/core/langchain_core/runnables/config.py:192](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `config`

#### `get_async_callback_manager_for_config`

- **Type**: function
- **Description**: Get an async callback manager for a config.

Args:
    config: The config.

Returns:
    The async callback manager.
- **Line**: 481
- **Reference**: [libs/core/langchain_core/runnables/config.py:481](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `config`

#### `get_callback_manager_for_config`

- **Type**: function
- **Description**: Get a callback manager for a config.

Args:
    config: The config.

Returns:
    The callback manager.
- **Line**: 465
- **Reference**: [libs/core/langchain_core/runnables/config.py:465](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `config`

#### `get_config_list`

- **Type**: function
- **Description**: Get a list of configs from a single config or a list of configs.

 It is useful for subclasses overriding batch() or abatch().

Args:
    config: The config or list of configs.
    length: The length 
- **Line**: 245
- **Reference**: [libs/core/langchain_core/runnables/config.py:245](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `config`, `length`

#### `get_executor_for_config`

- **Type**: function
- **Description**: Get an executor for a config.

Args:
    config: The config.

Yields:
    The executor.
- **Line**: 556
- **Reference**: [libs/core/langchain_core/runnables/config.py:556](../libs/core/langchain_core/runnables/config_docs.md)
- **Arguments**: `config`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `concurrent.futures.Executor`

- **Type**: import
- **Description**: Imported module or function: concurrent.futures.Executor

#### `concurrent.futures.Future`

- **Type**: import
- **Description**: Imported module or function: concurrent.futures.Future

#### `concurrent.futures.ThreadPoolExecutor`

- **Type**: import
- **Description**: Imported module or function: concurrent.futures.ThreadPoolExecutor

#### `contextlib.contextmanager`

- **Type**: import
- **Description**: Imported module or function: contextlib.contextmanager

#### `contextvars.Context`

- **Type**: import
- **Description**: Imported module or function: contextvars.Context

#### `contextvars.ContextVar`

- **Type**: import
- **Description**: Imported module or function: contextvars.ContextVar

#### `contextvars.Token`

- **Type**: import
- **Description**: Imported module or function: contextvars.Token

#### `contextvars.copy_context`

- **Type**: import
- **Description**: Imported module or function: contextvars.copy_context

#### `functools.partial`

- **Type**: import
- **Description**: Imported module or function: functools.partial

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `ContextVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Empty`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Even`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Executor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Future`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `LangChainTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `ParamSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Patch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Provided`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `RuntimeWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `Start`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py

#### `StopIteration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/config.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
