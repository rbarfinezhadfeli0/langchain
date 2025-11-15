# Keywords: libs/core/langchain_core/tracers/root_listeners.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/root_listeners.py`.

---

### Classs

#### `AsyncRootListenersTracer`

- **Type**: class
- **Description**: Async Tracer that calls listeners on run start, end, and error.
- **Line**: 78
- **Reference**: [libs/core/langchain_core/tracers/root_listeners.py:78](../libs/core/langchain_core/tracers/root_listeners_docs.md)
- **Methods**: `__init__`

#### `RootListenersTracer`

- **Type**: class
- **Description**: Tracer that calls listeners on run start, end, and error.
- **Line**: 23
- **Reference**: [libs/core/langchain_core/tracers/root_listeners.py:23](../libs/core/langchain_core/tracers/root_listeners_docs.md)
- **Methods**: `__init__`, `_persist_run`, `_on_run_create`, `_on_run_update`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the tracer.

Args:
    config: The runnable config.
    on_start: The listener to call on run start.
    on_end: The listener to call on run end.
    on_error: The listener to call on run e
- **Line**: 84
- **Reference**: [libs/core/langchain_core/tracers/root_listeners.py:84](../libs/core/langchain_core/tracers/root_listeners_docs.md)
- **Arguments**: `self`

#### `_on_run_create`

- **Type**: function
- **Description**: Function: _on_run_create
- **Line**: 58
- **Reference**: [libs/core/langchain_core/tracers/root_listeners.py:58](../libs/core/langchain_core/tracers/root_listeners_docs.md)
- **Arguments**: `self`, `run`

#### `_on_run_update`

- **Type**: function
- **Description**: Function: _on_run_update
- **Line**: 67
- **Reference**: [libs/core/langchain_core/tracers/root_listeners.py:67](../libs/core/langchain_core/tracers/root_listeners_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run`

- **Type**: function
- **Description**: Function: _persist_run
- **Line**: 53
- **Reference**: [libs/core/langchain_core/tracers/root_listeners.py:53](../libs/core/langchain_core/tracers/root_listeners_docs.md)
- **Arguments**: `self`, `run`

### Imports

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `langchain_core.runnables.config.acall_func_with_variable_args`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.acall_func_with_variable_args

#### `langchain_core.runnables.config.call_func_with_variable_args`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.call_func_with_variable_args

#### `langchain_core.tracers.base.AsyncBaseTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.base.AsyncBaseTracer

#### `langchain_core.tracers.base.BaseTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.base.BaseTracer

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `AsyncBaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `AsyncListener`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Listener`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Tracers`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `_arg_on_end`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `_arg_on_error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `_arg_on_start`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `_schema_format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `acall_func_with_variable_args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `call_func_with_variable_args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `entire`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `legacy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `listener`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `listeners`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `log_missing_parent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `method`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `missing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `on_end`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `on_error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `on_start`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py

#### `once`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/root_listeners.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
