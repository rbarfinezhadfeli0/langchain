# Keywords: libs/core/langchain_core/tracers/context.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/context.py`.

---

### Functions

#### `_get_trace_callbacks`

- **Type**: function
- **Description**: Function: _get_trace_callbacks
- **Line**: 103
- **Reference**: [libs/core/langchain_core/tracers/context.py:103](../libs/core/langchain_core/tracers/context_docs.md)
- **Arguments**: `project_name`, `example_id`, `callback_manager`

#### `_get_tracer_project`

- **Type**: function
- **Description**: Function: _get_tracer_project
- **Line**: 136
- **Reference**: [libs/core/langchain_core/tracers/context.py:136](../libs/core/langchain_core/tracers/context_docs.md)
- **Arguments**: 

#### `_tracing_v2_is_enabled`

- **Type**: function
- **Description**: Function: _tracing_v2_is_enabled
- **Line**: 130
- **Reference**: [libs/core/langchain_core/tracers/context.py:130](../libs/core/langchain_core/tracers/context_docs.md)
- **Arguments**: 

#### `collect_runs`

- **Type**: function
- **Description**: Collect all run traces in context.

Yields:
    The run collector callback handler.

Example:
    >>> with collect_runs() as runs_cb:
            chain.invoke("foo")
            run_id = runs_cb.trace
- **Line**: 84
- **Reference**: [libs/core/langchain_core/tracers/context.py:84](../libs/core/langchain_core/tracers/context_docs.md)
- **Arguments**: 

#### `register_configure_hook`

- **Type**: function
- **Description**: Register a configure hook.

Args:
    context_var: The context variable.
    inheritable: Whether the context variable is inheritable.
    handle_class: The callback handler class.
    env_var: The en
- **Line**: 169
- **Reference**: [libs/core/langchain_core/tracers/context.py:169](../libs/core/langchain_core/tracers/context_docs.md)
- **Arguments**: `context_var`, `inheritable`, `handle_class`, `env_var`

#### `tracing_v2_enabled`

- **Type**: function
- **Description**: Instruct LangChain to log all runs in context to LangSmith.

Args:
    project_name: The name of the project. Defaults to `'default'`.
    example_id: The ID of the example.
    tags: The tags to add 
- **Line**: 40
- **Reference**: [libs/core/langchain_core/tracers/context.py:40](../libs/core/langchain_core/tracers/context_docs.md)
- **Arguments**: `project_name`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `contextlib.contextmanager`

- **Type**: import
- **Description**: Imported module or function: contextlib.contextmanager

#### `contextvars.ContextVar`

- **Type**: import
- **Description**: Imported module or function: contextvars.ContextVar

#### `langchain_core.callbacks.base.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.base.BaseCallbackHandler

#### `langchain_core.callbacks.base.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.base.Callbacks

#### `langchain_core.callbacks.manager.AsyncCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManager

#### `langchain_core.callbacks.manager.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManager

#### `langchain_core.tracers.langchain.LangChainTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.langchain.LangChainTracer

#### `langchain_core.tracers.run_collector.RunCollectorCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.run_collector.RunCollectorCallbackHandler

#### `langsmith.Client`

- **Type**: import
- **Description**: Imported module or function: langsmith.Client

#### `langsmith.run_helpers`

- **Type**: import
- **Description**: Imported module or function: langsmith.run_helpers

#### `langsmith.utils`

- **Type**: import
- **Description**: Imported module or function: langsmith.utils

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `ContextVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Have`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Instruct`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `LangChainTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `LangSmithClient`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Register`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `RunCollectorCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Therefore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `_configure_hooks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `add_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `callback_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/context.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
