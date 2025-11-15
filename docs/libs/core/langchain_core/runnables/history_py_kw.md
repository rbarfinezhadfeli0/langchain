# Keywords: libs/core/langchain_core/runnables/history.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/history.py`.

---

### Classs

#### `RunnableWithMessageHistory`

- **Type**: class
- **Description**: `Runnable` that manages chat message history for another `Runnable`.

A chat message history is a sequence of messages that represent a conversation.

`RunnableWithMessageHistory` wraps another `Runna
- **Line**: 38
- **Reference**: [libs/core/langchain_core/runnables/history.py:38](../libs/core/langchain_core/runnables/history_docs.md)
- **Methods**: `__init__`, `config_specs`, `get_input_schema`, `OutputType`, `get_output_schema`, `_get_input_messages`, `_get_output_messages`, `_enter_history`, `_exit_history`, `_merge_configs`

### Functions

#### `OutputType`

- **Type**: function
- **Description**: Function: OutputType
- **Line**: 407
- **Reference**: [libs/core/langchain_core/runnables/history.py:407](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`

#### `__init__`

- **Type**: function
- **Description**: Initialize `RunnableWithMessageHistory`.

Args:
    runnable: The base `Runnable` to be wrapped.

        Must take as input one of:

        1. A list of `BaseMessage`
        2. A `dict` with one ke
- **Line**: 249
- **Reference**: [libs/core/langchain_core/runnables/history.py:249](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`, `runnable`, `get_session_history`

#### `_call_runnable_sync`

- **Type**: function
- **Description**: Function: _call_runnable_sync
- **Line**: 335
- **Reference**: [libs/core/langchain_core/runnables/history.py:335](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `_input`

#### `_enter_history`

- **Type**: function
- **Description**: Function: _enter_history
- **Line**: 512
- **Reference**: [libs/core/langchain_core/runnables/history.py:512](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`, `value`, `config`

#### `_exit_history`

- **Type**: function
- **Description**: Function: _exit_history
- **Line**: 538
- **Reference**: [libs/core/langchain_core/runnables/history.py:538](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`, `run`, `config`

#### `_get_input_messages`

- **Type**: function
- **Description**: Function: _get_input_messages
- **Line**: 443
- **Reference**: [libs/core/langchain_core/runnables/history.py:443](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`, `input_val`

#### `_get_output_messages`

- **Type**: function
- **Description**: Function: _get_output_messages
- **Line**: 481
- **Reference**: [libs/core/langchain_core/runnables/history.py:481](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`, `output_val`

#### `_get_parameter_names`

- **Type**: function
- **Description**: Get the parameter names of the `Callable`.
- **Line**: 619
- **Reference**: [libs/core/langchain_core/runnables/history.py:619](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `callable_`

#### `_merge_configs`

- **Type**: function
- **Description**: Function: _merge_configs
- **Line**: 572
- **Reference**: [libs/core/langchain_core/runnables/history.py:572](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`

#### `config_specs`

- **Type**: function
- **Description**: Get the configuration specs for the `RunnableWithMessageHistory`.
- **Line**: 377
- **Reference**: [libs/core/langchain_core/runnables/history.py:377](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`

#### `get_input_schema`

- **Type**: function
- **Description**: Function: get_input_schema
- **Line**: 384
- **Reference**: [libs/core/langchain_core/runnables/history.py:384](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`, `config`

#### `get_output_schema`

- **Type**: function
- **Description**: Get a Pydantic model that can be used to validate output to the `Runnable`.

`Runnable` objects that leverage the `configurable_fields` and
`configurable_alternatives` methods will have a dynamic outp
- **Line**: 411
- **Reference**: [libs/core/langchain_core/runnables/history.py:411](../libs/core/langchain_core/runnables/history_docs.md)
- **Arguments**: `self`, `config`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `BaseChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Configure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `GenericAlias`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `GetSessionHistoryCallable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `InMemoryHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `LanguageModelLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `MessagesOrDictWithMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `RedisChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `RunnableBindingBase`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `RunnableWithChatHistoryInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `RunnableWithChatHistoryOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Session`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `Specifying`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/history.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
