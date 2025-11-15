# Keywords: libs/core/langchain_core/runnables/router.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/router.py`.

---

### Classs

#### `RouterInput`

- **Type**: class
- **Description**: Router input.
- **Line**: 37
- **Reference**: [libs/core/langchain_core/runnables/router.py:37](../libs/core/langchain_core/runnables/router_docs.md)
- **Methods**: 

#### `RouterRunnable`

- **Type**: class
- **Description**: `Runnable` that routes to a set of `Runnable` based on `Input['key']`.

Returns the output of the selected Runnable.

Example:
    ```python
    from langchain_core.runnables.router import RouterRunna
- **Line**: 46
- **Reference**: [libs/core/langchain_core/runnables/router.py:46](../libs/core/langchain_core/runnables/router_docs.md)
- **Methods**: `config_specs`, `__init__`, `is_lc_serializable`, `get_lc_namespace`, `invoke`, `batch`, `stream`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a `RouterRunnable`.

Args:
    runnables: A mapping of keys to `Runnable` objects.
- **Line**: 73
- **Reference**: [libs/core/langchain_core/runnables/router.py:73](../libs/core/langchain_core/runnables/router_docs.md)
- **Arguments**: `self`, `runnables`

#### `batch`

- **Type**: function
- **Description**: Function: batch
- **Line**: 136
- **Reference**: [libs/core/langchain_core/runnables/router.py:136](../libs/core/langchain_core/runnables/router_docs.md)
- **Arguments**: `self`, `inputs`, `config`

#### `config_specs`

- **Type**: function
- **Description**: Function: config_specs
- **Line**: 68
- **Reference**: [libs/core/langchain_core/runnables/router.py:68](../libs/core/langchain_core/runnables/router_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "runnable"]`
- **Line**: 98
- **Reference**: [libs/core/langchain_core/runnables/router.py:98](../libs/core/langchain_core/runnables/router_docs.md)
- **Arguments**: `cls`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 153
- **Reference**: [libs/core/langchain_core/runnables/router.py:153](../libs/core/langchain_core/runnables/router_docs.md)
- **Arguments**: `runnable`, `input_`, `config`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 92
- **Reference**: [libs/core/langchain_core/runnables/router.py:92](../libs/core/langchain_core/runnables/router_docs.md)
- **Arguments**: `cls`

#### `stream`

- **Type**: function
- **Description**: Function: stream
- **Line**: 209
- **Reference**: [libs/core/langchain_core/runnables/router.py:209](../libs/core/langchain_core/runnables/router_docs.md)
- **Arguments**: `self`, `input`, `config`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_core.runnables.base.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.Runnable

#### `langchain_core.runnables.base.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableSerializable

#### `langchain_core.runnables.base.coerce_to_runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.coerce_to_runnable

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `langchain_core.runnables.config.get_config_list`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.get_config_list

#### `langchain_core.runnables.config.get_executor_for_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.get_executor_for_config

#### `langchain_core.runnables.utils.ConfigurableFieldSpec`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.ConfigurableFieldSpec

#### `langchain_core.runnables.utils.Input`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Input

#### `langchain_core.runnables.utils.Output`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Output

#### `langchain_core.runnables.utils.gather_with_concurrency`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.gather_with_concurrency

#### `langchain_core.runnables.utils.get_unique_config_specs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.get_unique_config_specs

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.TypedDict`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.TypedDict

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Router`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `Runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `actual_input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `actual_inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `associated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `coerce_to_runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `configs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `corresponding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/router.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
