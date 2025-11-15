# Keywords: libs/core/langchain_core/runnables/utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/utils.py`.

---

### Classs

#### `AddableDict`

- **Type**: class
- **Description**: Dictionary that can be added to another dictionary.
- **Line**: 460
- **Reference**: [libs/core/langchain_core/runnables/utils.py:460](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__add__`, `__radd__`

#### `ConfigurableField`

- **Type**: class
- **Description**: Field that can be configured by the user.
- **Line**: 550
- **Reference**: [libs/core/langchain_core/runnables/utils.py:550](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__hash__`

#### `ConfigurableFieldMultiOption`

- **Type**: class
- **Description**: Field that can be configured by the user with multiple default values.
- **Line**: 590
- **Reference**: [libs/core/langchain_core/runnables/utils.py:590](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__hash__`

#### `ConfigurableFieldSingleOption`

- **Type**: class
- **Description**: Field that can be configured by the user with a default value.
- **Line**: 569
- **Reference**: [libs/core/langchain_core/runnables/utils.py:569](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__hash__`

#### `ConfigurableFieldSpec`

- **Type**: class
- **Description**: Field that can be configured by the user. It is a specification of a field.
- **Line**: 616
- **Reference**: [libs/core/langchain_core/runnables/utils.py:616](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: 

#### `FunctionNonLocals`

- **Type**: class
- **Description**: Get the nonlocal variables accessed of a function.
- **Line**: 298
- **Reference**: [libs/core/langchain_core/runnables/utils.py:298](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__init__`, `visit_FunctionDef`, `visit_AsyncFunctionDef`, `visit_Lambda`

#### `GetLambdaSource`

- **Type**: class
- **Description**: Get the source code of a lambda function.
- **Line**: 339
- **Reference**: [libs/core/langchain_core/runnables/utils.py:339](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__init__`, `visit_Lambda`

#### `IsFunctionArgDict`

- **Type**: class
- **Description**: Check if the first argument of a function is a dict.
- **Line**: 202
- **Reference**: [libs/core/langchain_core/runnables/utils.py:202](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__init__`, `visit_Lambda`, `visit_FunctionDef`, `visit_AsyncFunctionDef`

#### `IsLocalDict`

- **Type**: class
- **Description**: Check if a name is a local dict.
- **Line**: 152
- **Reference**: [libs/core/langchain_core/runnables/utils.py:152](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__init__`, `visit_Subscript`, `visit_Call`

#### `NonLocals`

- **Type**: class
- **Description**: Get nonlocal variables accessed.
- **Line**: 246
- **Reference**: [libs/core/langchain_core/runnables/utils.py:246](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__init__`, `visit_Name`, `visit_Attribute`

#### `SupportsAdd`

- **Type**: class
- **Description**: Protocol for objects that support addition.
- **Line**: 510
- **Reference**: [libs/core/langchain_core/runnables/utils.py:510](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__add__`

#### `_RootEventFilter`

- **Type**: class
- **Description**: Class definition: _RootEventFilter
- **Line**: 667
- **Reference**: [libs/core/langchain_core/runnables/utils.py:667](../libs/core/langchain_core/runnables/utils_docs.md)
- **Methods**: `__init__`, `include_event`

### Functions

#### `__add__`

- **Type**: function
- **Description**: Add the object to another object.
- **Line**: 513
- **Reference**: [libs/core/langchain_core/runnables/utils.py:513](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: 

#### `__hash__`

- **Type**: function
- **Description**: Function: __hash__
- **Line**: 607
- **Reference**: [libs/core/langchain_core/runnables/utils.py:607](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `self`

#### `__init__`

- **Type**: function
- **Description**: Utility to filter the root event in the astream_events implementation.

This is simply binding the arguments to the namespace to make save on
a bit of typing in the astream_events implementation.
- **Line**: 668
- **Reference**: [libs/core/langchain_core/runnables/utils.py:668](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `self`

#### `__radd__`

- **Type**: function
- **Description**: Add this dictionary to another dictionary.

Args:
    other: The other dictionary to be added to.

Returns:
    A dictionary that is the result of adding the two dictionaries.
- **Line**: 484
- **Reference**: [libs/core/langchain_core/runnables/utils.py:484](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `self`, `other`

#### `accepts_config`

- **Type**: function
- **Description**: Check if a callable accepts a config argument.

Args:
    callable: The callable to check.

Returns:
    `True` if the callable accepts a config argument, `False` otherwise.
- **Line**: 93
- **Reference**: [libs/core/langchain_core/runnables/utils.py:93](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `callable`

#### `accepts_context`

- **Type**: function
- **Description**: Check if a callable accepts a context argument.

Args:
    callable: The callable to check.

Returns:
    `True` if the callable accepts a context argument, `False` otherwise.
- **Line**: 108
- **Reference**: [libs/core/langchain_core/runnables/utils.py:108](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `callable`

#### `accepts_run_manager`

- **Type**: function
- **Description**: Check if a callable accepts a run_manager argument.

Args:
    callable: The callable to check.

Returns:
    `True` if the callable accepts a run_manager argument, `False` otherwise.
- **Line**: 78
- **Reference**: [libs/core/langchain_core/runnables/utils.py:78](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `callable`

#### `add`

- **Type**: function
- **Description**: Add a sequence of addable objects together.

Args:
    addables: The addable objects to add.

Returns:
    The result of adding the addable objects.
- **Line**: 520
- **Reference**: [libs/core/langchain_core/runnables/utils.py:520](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `addables`

#### `asyncio_accepts_context`

- **Type**: function
- **Description**: Check if asyncio.create_task accepts a `context` arg.

Returns:
    True if `asyncio.create_task` accepts a context argument, `False` otherwise.
- **Line**: 123
- **Reference**: [libs/core/langchain_core/runnables/utils.py:123](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: 

#### `coro_with_context`

- **Type**: function
- **Description**: Await a coroutine with a context.

Args:
    coro: The coroutine to await.
    context: The context to use.
    create_task: Whether to create a task.

Returns:
    The coroutine with the context.
- **Line**: 132
- **Reference**: [libs/core/langchain_core/runnables/utils.py:132](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `coro`, `context`

#### `get_function_first_arg_dict_keys`

- **Type**: function
- **Description**: Get the keys of the first argument of a function if it is a dict.

Args:
    func: The function to check.

Returns:
    The keys of the first argument if it is a dict, None otherwise.
- **Line**: 359
- **Reference**: [libs/core/langchain_core/runnables/utils.py:359](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `func`

#### `get_function_nonlocals`

- **Type**: function
- **Description**: Get the nonlocal variables accessed by a function.

Args:
    func: The function to check.

Returns:
    The nonlocal variables accessed by the function.
- **Line**: 402
- **Reference**: [libs/core/langchain_core/runnables/utils.py:402](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `func`

#### `get_lambda_source`

- **Type**: function
- **Description**: Get the source code of a lambda function.

Args:
    func: a Callable that can be a lambda function.

Returns:
    the source code of the lambda function.
- **Line**: 378
- **Reference**: [libs/core/langchain_core/runnables/utils.py:378](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `func`

#### `get_unique_config_specs`

- **Type**: function
- **Description**: Get the unique config specs from a sequence of config specs.

Args:
    specs: The config specs.

Returns:
    The unique config specs.

Raises:
    ValueError: If the runnable sequence contains confl
- **Line**: 635
- **Reference**: [libs/core/langchain_core/runnables/utils.py:635](../libs/core/langchain_core/runnables/utils_docs.md)
- **Arguments**: `specs`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `ast`

- **Type**: import
- **Description**: Imported module or function: ast

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.AsyncIterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterable

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Coroutine`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Coroutine

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `contextvars.Context`

- **Type**: import
- **Description**: Imported module or function: contextvars.Context

#### `functools.lru_cache`

- **Type**: import
- **Description**: Imported module or function: functools.lru_cache

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Addable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `AnyConfigurableField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `AsyncFunctionDef`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `AsyncIterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `B004`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Constant`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Coroutine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `F401`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `FunctionDef`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Gather`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Indent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Lambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `NamedTuple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `NodeVisitor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `OSError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `PLC0105`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `RunnableSequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Semaphore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Store`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `StreamEvent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py

#### `Subscript`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
