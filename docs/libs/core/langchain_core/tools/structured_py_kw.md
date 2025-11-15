# Keywords: libs/core/langchain_core/tools/structured.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tools/structured.py`.

---

### Classs

#### `StructuredTool`

- **Type**: class
- **Description**: Tool that can operate on any number of inputs.
- **Line**: 36
- **Reference**: [libs/core/langchain_core/tools/structured.py:36](../libs/core/langchain_core/tools/structured_docs.md)
- **Methods**: `_run`, `from_function`

### Functions

#### `_filter_schema_args`

- **Type**: function
- **Description**: Function: _filter_schema_args
- **Line**: 245
- **Reference**: [libs/core/langchain_core/tools/structured.py:245](../libs/core/langchain_core/tools/structured_docs.md)
- **Arguments**: `func`

#### `_run`

- **Type**: function
- **Description**: Use the tool.

Args:
    *args: Positional arguments to pass to the tool
    config: Configuration for the run
    run_manager: Optional callback manager to use for the run
    **kwargs: Keyword argum
- **Line**: 67
- **Reference**: [libs/core/langchain_core/tools/structured.py:67](../libs/core/langchain_core/tools/structured_docs.md)
- **Arguments**: `self`

#### `from_function`

- **Type**: function
- **Description**: Create tool from a given function.

A classmethod that helps to create a tool from a function.

Args:
    func: The function from which to create a tool.
    coroutine: The async function from which t
- **Line**: 126
- **Reference**: [libs/core/langchain_core/tools/structured.py:126](../libs/core/langchain_core/tools/structured_docs.md)
- **Arguments**: `cls`, `func`, `coroutine`, `name`, `description`, `return_direct`, `args_schema`, `infer_schema`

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

#### `langchain_core.tools.base.FILTERED_ARGS`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.FILTERED_ARGS

#### `langchain_core.tools.base._get_runnable_config_param`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base._get_runnable_config_param

#### `langchain_core.tools.base.create_schema_from_function`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.create_schema_from_function

#### `langchain_core.utils.pydantic.is_basemodel_subclass`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.is_basemodel_subclass

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.SkipValidation`

- **Type**: import
- **Description**: Imported module or function: pydantic.SkipValidation

#### `textwrap`

- **Type**: import
- **Description**: Imported module or function: textwrap

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `ArgsSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `AsyncCallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `CallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Google`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Positional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Searches`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `SkipValidation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Structured`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Style`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `__doc__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py

#### `_arun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/structured.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
