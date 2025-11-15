# Keywords: libs/core/langchain_core/runnables/passthrough.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/passthrough.py`.

---

### Classs

#### `RunnableAssign`

- **Type**: class
- **Description**: Runnable that assigns key-value pairs to `dict[str, Any]` inputs.

The `RunnableAssign` class takes input dictionaries and, through a
`RunnableParallel` instance, applies transformations, then combine
- **Line**: 352
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:352](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Methods**: `__init__`, `is_lc_serializable`, `get_lc_namespace`, `get_name`, `get_input_schema`, `get_output_schema`, `config_specs`, `get_graph`, `_invoke`, `invoke`

#### `RunnablePassthrough`

- **Type**: class
- **Description**: Runnable to passthrough inputs unchanged or with additional keys.

This `Runnable` behaves almost like the identity function, except that it
can be configured to add additional keys to the output, if 
- **Line**: 74
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:74](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Methods**: `__repr_args__`, `__init__`, `is_lc_serializable`, `get_lc_namespace`, `InputType`, `OutputType`, `assign`, `invoke`, `transform`, `stream`

#### `RunnablePick`

- **Type**: class
- **Description**: `Runnable` that picks keys from `dict[str, Any]` inputs.

`RunnablePick` class represents a `Runnable` that selectively picks keys from a
dictionary input. It allows you to specify one or more keys to
- **Line**: 671
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:671](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Methods**: `__init__`, `is_lc_serializable`, `get_lc_namespace`, `get_name`, `_pick`, `_invoke`, `invoke`, `_transform`, `transform`, `stream`

### Functions

#### `InputType`

- **Type**: function
- **Description**: Function: InputType
- **Line**: 197
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:197](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`

#### `OutputType`

- **Type**: function
- **Description**: Function: OutputType
- **Line**: 202
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:202](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`

#### `__init__`

- **Type**: function
- **Description**: Create a `RunnablePick`.

Args:
    keys: A single key or a list of keys to pick from the input dictionary.
- **Line**: 710
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:710](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `keys`

#### `__repr_args__`

- **Type**: function
- **Description**: Function: __repr_args__
- **Line**: 148
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:148](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`

#### `_invoke`

- **Type**: function
- **Description**: Function: _invoke
- **Line**: 756
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:756](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `value`

#### `_pick`

- **Type**: function
- **Description**: Function: _pick
- **Line**: 744
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:744](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `value`

#### `_transform`

- **Type**: function
- **Description**: Function: _transform
- **Line**: 786
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:786](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `chunks`

#### `assign`

- **Type**: function
- **Description**: Merge the Dict input with the output produced by the mapping argument.

Args:
    **kwargs: `Runnable`, `Callable` or a `Mapping` from keys to `Runnable`
        objects or `Callable`s.

Returns:
    
- **Line**: 207
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:207](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `cls`

#### `config_specs`

- **Type**: function
- **Description**: Function: config_specs
- **Line**: 464
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:464](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`

#### `get_graph`

- **Type**: function
- **Description**: Function: get_graph
- **Line**: 468
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:468](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `config`

#### `get_input_schema`

- **Type**: function
- **Description**: Function: get_input_schema
- **Line**: 429
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:429](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `config`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "runnable"]`
- **Line**: 726
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:726](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `cls`

#### `get_name`

- **Type**: function
- **Description**: Function: get_name
- **Line**: 735
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:735](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `suffix`

#### `get_output_schema`

- **Type**: function
- **Description**: Function: get_output_schema
- **Line**: 438
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:438](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `self`, `config`

#### `identity`

- **Type**: function
- **Description**: Identity function.

Args:
    x: Input.

Returns:
    Output.
- **Line**: 50
- **Reference**: [libs/core/langchain_core/runnables/passthrough.py:50](../libs/core/langchain_core/runnables/passthrough_docs.md)
- **Arguments**: `x`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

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

### Identifiers

#### `AddableDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Asynchronous`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Graph`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Identity`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `John`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Original`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Other`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Parsing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `RecursionError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `RootModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `RunnableAssignOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `RunnableParallel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Single`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Synchronous`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `Task`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/passthrough.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
