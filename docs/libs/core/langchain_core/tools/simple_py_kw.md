# Keywords: libs/core/langchain_core/tools/simple.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tools/simple.py`.

---

### Classs

#### `Tool`

- **Type**: class
- **Description**: Tool that takes in function or coroutine directly.
- **Line**: 30
- **Reference**: [libs/core/langchain_core/tools/simple.py:30](../libs/core/langchain_core/tools/simple_docs.md)
- **Methods**: `args`, `_to_args_and_kwargs`, `_run`, `__init__`, `from_function`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize tool.
- **Line**: 155
- **Reference**: [libs/core/langchain_core/tools/simple.py:155](../libs/core/langchain_core/tools/simple_docs.md)
- **Arguments**: `self`, `name`, `func`, `description`

#### `_run`

- **Type**: function
- **Description**: Use the tool.

Args:
    *args: Positional arguments to pass to the tool
    config: Configuration for the run
    run_manager: Optional callback manager to use for the run
    **kwargs: Keyword argum
- **Line**: 96
- **Reference**: [libs/core/langchain_core/tools/simple.py:96](../libs/core/langchain_core/tools/simple_docs.md)
- **Arguments**: `self`

#### `_to_args_and_kwargs`

- **Type**: function
- **Description**: Convert tool input to Pydantic model.

Args:
    tool_input: The input to the tool.
    tool_call_id: The ID of the tool call.

Raises:
    ToolException: If the tool input is invalid.

Returns:
    T
- **Line**: 69
- **Reference**: [libs/core/langchain_core/tools/simple.py:69](../libs/core/langchain_core/tools/simple_docs.md)
- **Arguments**: `self`, `tool_input`, `tool_call_id`

#### `args`

- **Type**: function
- **Description**: The tool's input arguments.

Returns:
    The input arguments for the tool.
- **Line**: 57
- **Reference**: [libs/core/langchain_core/tools/simple.py:57](../libs/core/langchain_core/tools/simple_docs.md)
- **Arguments**: `self`

#### `from_function`

- **Type**: function
- **Description**: Initialize tool from a function.

Args:
    func: The function to create the tool from.
    name: The name of the tool.
    description: The description of the tool.
    return_direct: Whether to retu
- **Line**: 162
- **Reference**: [libs/core/langchain_core/tools/simple.py:162](../libs/core/langchain_core/tools/simple_docs.md)
- **Arguments**: `cls`, `func`, `name`, `description`, `return_direct`, `args_schema`, `coroutine`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `inspect.signature`

- **Type**: import
- **Description**: Imported module or function: inspect.signature

#### `langchain_core.callbacks.AsyncCallbackManagerForToolRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForToolRun

#### `langchain_core.callbacks.CallbackManagerForToolRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForToolRun

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `langchain_core.tools.base.ArgsSchema`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.ArgsSchema

#### `langchain_core.tools.base.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.BaseTool

#### `langchain_core.tools.base.ToolException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.ToolException

#### `langchain_core.tools.base._get_runnable_config_param`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base._get_runnable_config_param

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `ArgsSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `AsyncCallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `CallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Consider`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `NOTE`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Positional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `StructuredTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `ToolException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `_arun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `_get_runnable_config_param`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `all_args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `ambiguous`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `args_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `assume`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `asynchronous`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/simple.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
