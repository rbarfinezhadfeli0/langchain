# Keywords: libs/core/langchain_core/runnables/branch.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/branch.py`.

---

### Classs

#### `RunnableBranch`

- **Type**: class
- **Description**: `Runnable` that selects which branch to run based on a condition.

The `Runnable` is initialized with a list of `(condition, Runnable)` pairs and
a default branch.

When operating on an input, the fir
- **Line**: 42
- **Reference**: [libs/core/langchain_core/runnables/branch.py:42](../libs/core/langchain_core/runnables/branch_docs.md)
- **Methods**: `__init__`, `is_lc_serializable`, `get_lc_namespace`, `get_input_schema`, `config_specs`, `invoke`, `stream`

### Functions

#### `__init__`

- **Type**: function
- **Description**: A `Runnable` that runs one of two branches based on a condition.

Args:
    *branches: A list of `(condition, Runnable)` pairs.
        Defaults a `Runnable` to run if no condition is met.

Raises:
  
- **Line**: 74
- **Reference**: [libs/core/langchain_core/runnables/branch.py:74](../libs/core/langchain_core/runnables/branch_docs.md)
- **Arguments**: `self`

#### `config_specs`

- **Type**: function
- **Description**: Function: config_specs
- **Line**: 177
- **Reference**: [libs/core/langchain_core/runnables/branch.py:177](../libs/core/langchain_core/runnables/branch_docs.md)
- **Arguments**: `self`

#### `get_input_schema`

- **Type**: function
- **Description**: Function: get_input_schema
- **Line**: 159
- **Reference**: [libs/core/langchain_core/runnables/branch.py:159](../libs/core/langchain_core/runnables/branch_docs.md)
- **Arguments**: `self`, `config`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "runnable"]`
- **Line**: 150
- **Reference**: [libs/core/langchain_core/runnables/branch.py:150](../libs/core/langchain_core/runnables/branch_docs.md)
- **Arguments**: `cls`

#### `invoke`

- **Type**: function
- **Description**: First evaluates the condition, then delegate to `True` or `False` branch.

Args:
    input: The input to the `Runnable`.
    config: The configuration for the `Runnable`.
    **kwargs: Additional keyw
- **Line**: 189
- **Reference**: [libs/core/langchain_core/runnables/branch.py:189](../libs/core/langchain_core/runnables/branch_docs.md)
- **Arguments**: `self`, `input`, `config`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 144
- **Reference**: [libs/core/langchain_core/runnables/branch.py:144](../libs/core/langchain_core/runnables/branch_docs.md)
- **Arguments**: `cls`

#### `stream`

- **Type**: function
- **Description**: First evaluates the condition, then delegate to `True` or `False` branch.

Args:
    input: The input to the `Runnable`.
    config: The configuration for the Runna`ble.
    **kwargs: Additional keywo
- **Line**: 296
- **Reference**: [libs/core/langchain_core/runnables/branch.py:296](../libs/core/langchain_core/runnables/branch_docs.md)
- **Arguments**: `self`, `input`, `config`

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.runnables.base.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.Runnable

#### `langchain_core.runnables.base.RunnableLike`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableLike

#### `langchain_core.runnables.base.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableSerializable

#### `langchain_core.runnables.base.coerce_to_runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.coerce_to_runnable

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `langchain_core.runnables.config.ensure_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.ensure_config

#### `langchain_core.runnables.config.get_async_callback_manager_for_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.get_async_callback_manager_for_config

#### `langchain_core.runnables.config.get_callback_manager_for_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.get_callback_manager_for_config

#### `langchain_core.runnables.config.patch_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.patch_config

#### `langchain_core.runnables.utils.ConfigurableFieldSpec`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.ConfigurableFieldSpec

#### `langchain_core.runnables.utils.Input`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Input

#### `langchain_core.runnables.utils.Output`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Output

#### `langchain_core.runnables.utils.get_unique_config_specs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.get_unique_config_specs

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `HELLO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Runna`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `RunnableLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `branch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `branches`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `branches_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py

#### `callback_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/branch.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
