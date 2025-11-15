# Keywords: libs/core/langchain_core/runnables/configurable.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/configurable.py`.

---

### Classs

#### `DynamicRunnable`

- **Type**: class
- **Description**: Serializable `Runnable` that can be dynamically configured.

A `DynamicRunnable` should be initiated using the `configurable_fields` or
`configurable_alternatives` method of a `Runnable`.
- **Line**: 49
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:49](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Methods**: `is_lc_serializable`, `get_lc_namespace`, `InputType`, `OutputType`, `get_input_schema`, `get_output_schema`, `get_graph`, `with_config`, `prepare`, `_prepare`

#### `RunnableConfigurableAlternatives`

- **Type**: class
- **Description**: `Runnable` that can be dynamically configured.

A `RunnableConfigurableAlternatives` should be initiated using the
`configurable_alternatives` method of a `Runnable` or can be
initiated directly as we
- **Line**: 475
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:475](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Methods**: `config_specs`, `configurable_fields`, `_prepare`

#### `RunnableConfigurableFields`

- **Type**: class
- **Description**: `Runnable` that can be dynamically configured.

A `RunnableConfigurableFields` should be initiated using the
`configurable_fields` method of a `Runnable`.

Here is an example of using a `RunnableConfi
- **Line**: 318
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:318](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Methods**: `config_specs`, `configurable_fields`, `_prepare`

#### `StrEnum`

- **Type**: class
- **Description**: String enum.
- **Line**: 463
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:463](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Methods**: 

### Functions

#### `InputType`

- **Type**: function
- **Description**: Function: InputType
- **Line**: 84
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:84](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`

#### `OutputType`

- **Type**: function
- **Description**: Function: OutputType
- **Line**: 89
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:89](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`

#### `__getattr__`

- **Type**: function
- **Description**: Function: __getattr__
- **Line**: 280
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:280](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`, `name`

#### `_prepare`

- **Type**: function
- **Description**: Function: _prepare
- **Line**: 612
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:612](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`, `config`

#### `_strremoveprefix`

- **Type**: function
- **Description**: `str.removeprefix()` is only available in Python 3.9+.
- **Line**: 641
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:641](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `s`, `prefix`

#### `batch`

- **Type**: function
- **Description**: Function: batch
- **Line**: 156
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:156](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`, `inputs`, `config`

#### `config_specs`

- **Type**: function
- **Description**: Function: config_specs
- **Line**: 553
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:553](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`

#### `configurable_fields`

- **Type**: function
- **Description**: Function: configurable_fields
- **Line**: 601
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:601](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`

#### `get_graph`

- **Type**: function
- **Description**: Function: get_graph
- **Line**: 105
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:105](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`, `config`

#### `get_input_schema`

- **Type**: function
- **Description**: Function: get_input_schema
- **Line**: 93
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:93](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`, `config`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "runnable"]`
- **Line**: 74
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:74](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `cls`

#### `get_output_schema`

- **Type**: function
- **Description**: Function: get_output_schema
- **Line**: 98
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:98](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `self`, `config`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 178
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:178](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `prepared`, `input_`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 68
- **Reference**: [libs/core/langchain_core/runnables/configurable.py:68](../libs/core/langchain_core/runnables/configurable_docs.md)
- **Arguments**: `cls`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `enum`

- **Type**: import
- **Description**: Imported module or function: enum

#### `functools.wraps`

- **Type**: import
- **Description**: Imported module or function: functools.wraps

#### `langchain_core.runnables.base.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.Runnable

### Identifiers

#### `AnyConfigurableField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Commit`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `ConfigurableField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `ConfigurableFieldMultiOption`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `ConfigurableFieldSingleOption`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Equivalently`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Graph`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `HubRunnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `HubRunnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Invoking`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `LCEL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Pick`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Prepare`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `RunnableSequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `SLF001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Sadly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Tell`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py

#### `Temperature`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/configurable.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
