# Keywords: libs/core/langchain_core/runnables/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/base.py`.

---

### Classs

#### `Runnable`

- **Type**: class
- **Description**: A unit of work that can be invoked, batched, streamed, transformed and composed.

Key Methods
===========

- **`invoke`/`ainvoke`**: Transforms a single input into an output.
- **`batch`/`abatch`**: E
- **Line**: 124
- **Reference**: [libs/core/langchain_core/runnables/base.py:124](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `get_name`, `InputType`, `OutputType`, `input_schema`, `get_input_schema`, `get_input_jsonschema`, `output_schema`, `get_output_schema`, `get_output_jsonschema`, `config_specs`

#### `RunnableBinding`

- **Type**: class
- **Description**: Wrap a `Runnable` with additional functionality.

A `RunnableBinding` can be thought of as a "runnable decorator" that
preserves the essential features of `Runnable`; i.e., batching, streaming,
and as
- **Line**: 5771
- **Reference**: [libs/core/langchain_core/runnables/base.py:5771](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `bind`, `with_config`, `with_listeners`, `with_types`, `with_retry`, `__getattr__`

#### `RunnableBindingBase`

- **Type**: class
- **Description**: `Runnable` that delegates calls to another `Runnable` with a set of `**kwargs`.

Use only if creating a new `RunnableBinding` subclass with different `__init__`
args.

See documentation for `RunnableB
- **Line**: 5369
- **Reference**: [libs/core/langchain_core/runnables/base.py:5369](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `__init__`, `get_name`, `InputType`, `OutputType`, `get_input_schema`, `get_output_schema`, `config_specs`, `get_graph`, `is_lc_serializable`, `get_lc_namespace`

#### `RunnableEach`

- **Type**: class
- **Description**: RunnableEach class.

`Runnable` that calls another `Runnable` for each element of the input sequence.

It allows you to call multiple inputs with the bounded `Runnable`.

`RunnableEach` makes it easy 
- **Line**: 5252
- **Reference**: [libs/core/langchain_core/runnables/base.py:5252](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `get_name`, `bind`, `with_config`, `with_listeners`, `with_alisteners`

#### `RunnableEachBase`

- **Type**: class
- **Description**: RunnableEachBase class.

`Runnable` that calls another `Runnable` for each element of the input sequence.

Use only if creating a new `RunnableEach` subclass with different `__init__`
args.

See docum
- **Line**: 5111
- **Reference**: [libs/core/langchain_core/runnables/base.py:5111](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `InputType`, `get_input_schema`, `OutputType`, `get_output_schema`, `config_specs`, `get_graph`, `is_lc_serializable`, `get_lc_namespace`, `_invoke`, `invoke`

#### `RunnableGenerator`

- **Type**: class
- **Description**: `Runnable` that runs a generator function.

`RunnableGenerator`s can be instantiated directly or by using a generator within
a sequence.

`RunnableGenerator`s can be used to implement custom behavior,
- **Line**: 4068
- **Reference**: [libs/core/langchain_core/runnables/base.py:4068](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `__init__`, `InputType`, `get_input_schema`, `OutputType`, `get_output_schema`, `__eq__`, `__repr__`, `transform`, `stream`, `invoke`

#### `RunnableLambda`

- **Type**: class
- **Description**: `RunnableLambda` converts a python callable into a `Runnable`.

Wrapping a callable in a `RunnableLambda` makes the callable usable
within either a sync or async context.

`RunnableLambda` can be comp
- **Line**: 4370
- **Reference**: [libs/core/langchain_core/runnables/base.py:4370](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `__init__`, `InputType`, `get_input_schema`, `OutputType`, `get_output_schema`, `deps`, `config_specs`, `get_graph`, `__eq__`, `__repr__`

#### `RunnableParallel`

- **Type**: class
- **Description**: Runnable that runs a mapping of `Runnable`s in parallel.

Returns a mapping of their outputs.

`RunnableParallel` is one of the two main composition primitives,
alongside `RunnableSequence`. It invoke
- **Line**: 3537
- **Reference**: [libs/core/langchain_core/runnables/base.py:3537](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `__init__`, `is_lc_serializable`, `get_lc_namespace`, `get_name`, `InputType`, `get_input_schema`, `get_output_schema`, `config_specs`, `get_graph`, `__repr__`

#### `RunnableSequence`

- **Type**: class
- **Description**: Sequence of `Runnable` objects, where the output of one is the input of the next.

**`RunnableSequence`** is the most important composition operator in LangChain
as it is used in virtually every chain
- **Line**: 2789
- **Reference**: [libs/core/langchain_core/runnables/base.py:2789](../libs/core/langchain_core/runnables/base_docs.md)
- **Methods**: `__init__`, `get_lc_namespace`, `steps`, `is_lc_serializable`, `InputType`, `OutputType`, `get_input_schema`, `get_output_schema`, `config_specs`, `get_graph`

### Functions

#### `InputType`

- **Type**: function
- **Description**: Function: InputType
- **Line**: 5468
- **Reference**: [libs/core/langchain_core/runnables/base.py:5468](../libs/core/langchain_core/runnables/base_docs.md)
- **Arguments**: `self`

#### `OutputType`

- **Type**: function
- **Description**: Function: OutputType
- **Line**: 5477
- **Reference**: [libs/core/langchain_core/runnables/base.py:5477](../libs/core/langchain_core/runnables/base_docs.md)
- **Arguments**: `self`

### Identifiers

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Accepts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AddableDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Alternatively`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AnyConfigurableField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Assemble`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Assigns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AsyncGenerator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AsyncListener`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AsyncRootListenersTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Batch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Batching`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Below`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Biology`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Buggy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Built`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Called`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Calls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `ChatOllama`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
