# Keywords: libs/core/langchain_core/runnables/fallbacks.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/fallbacks.py`.

---

### Classs

#### `RunnableWithFallbacks`

- **Type**: class
- **Description**: `Runnable` that can fallback to other `Runnable`s if it fails.

External APIs (e.g., APIs for a language model) may at times experience
degraded performance or even downtime.

In these cases, it can b
- **Line**: 37
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:37](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Methods**: `InputType`, `OutputType`, `get_input_schema`, `get_output_schema`, `config_specs`, `is_lc_serializable`, `get_lc_namespace`, `runnables`, `invoke`, `batch`

### Functions

#### `InputType`

- **Type**: function
- **Description**: Function: InputType
- **Line**: 113
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:113](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`

#### `OutputType`

- **Type**: function
- **Description**: Function: OutputType
- **Line**: 118
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:118](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`

#### `__getattr__`

- **Type**: function
- **Description**: Get an attribute from the wrapped `Runnable` and its fallbacks.

Returns:
    If the attribute is anything other than a method that outputs a `Runnable`,
    returns `getattr(self.runnable, name)`. If
- **Line**: 594
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:594](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`, `name`

#### `_is_runnable_type`

- **Type**: function
- **Description**: Function: _is_runnable_type
- **Line**: 657
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:657](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `type_`

#### `_returns_runnable`

- **Type**: function
- **Description**: Function: _returns_runnable
- **Line**: 650
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:650](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `attr`

#### `batch`

- **Type**: function
- **Description**: Function: batch
- **Line**: 267
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:267](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`, `inputs`, `config`

#### `config_specs`

- **Type**: function
- **Description**: Function: config_specs
- **Line**: 133
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:133](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`

#### `get_input_schema`

- **Type**: function
- **Description**: Function: get_input_schema
- **Line**: 122
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:122](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`, `config`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "runnable"]`
- **Line**: 148
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:148](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `cls`

#### `get_output_schema`

- **Type**: function
- **Description**: Function: get_output_schema
- **Line**: 126
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:126](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`, `config`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 167
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:167](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `self`, `input`, `config`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 142
- **Reference**: [libs/core/langchain_core/runnables/fallbacks.py:142](../libs/core/langchain_core/runnables/fallbacks_docs.md)
- **Arguments**: `cls`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `functools.wraps`

- **Type**: import
- **Description**: Imported module or function: functools.wraps

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

#### `langchain_core.callbacks.manager.AsyncCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManager

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.manager.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManager

#### `langchain_core.runnables.base.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.Runnable

#### `langchain_core.runnables.base.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableSerializable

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

#### `langchain_core.runnables.config.get_config_list`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.get_config_list

### Identifiers

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Equivalent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `External`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Fallbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `However`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Looks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `RunnableBinding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Tell`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `While`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `__args__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `__origin__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/fallbacks.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
