# Keywords: libs/core/langchain_core/tools/convert.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tools/convert.py`.

---

### Functions

#### `_create_tool_factory`

- **Type**: function
- **Description**: Create a decorator that takes a callable and returns a tool.

Args:
    tool_name: The name that will be assigned to the tool.

Returns:
    A function that takes a callable or Runnable and returns a 
- **Line**: 239
- **Reference**: [libs/core/langchain_core/tools/convert.py:239](../libs/core/langchain_core/tools/convert_docs.md)
- **Arguments**: `tool_name`

#### `_get_description_from_runnable`

- **Type**: function
- **Description**: Generate a placeholder description of a runnable.
- **Line**: 371
- **Reference**: [libs/core/langchain_core/tools/convert.py:371](../libs/core/langchain_core/tools/convert_docs.md)
- **Arguments**: `runnable`

#### `_get_schema_from_runnable_and_arg_types`

- **Type**: function
- **Description**: Infer args_schema for tool.
- **Line**: 377
- **Reference**: [libs/core/langchain_core/tools/convert.py:377](../libs/core/langchain_core/tools/convert_docs.md)
- **Arguments**: `runnable`, `name`, `arg_types`

#### `_partial`

- **Type**: function
- **Description**: Partial function that takes a callable and returns a tool.
- **Line**: 362
- **Reference**: [libs/core/langchain_core/tools/convert.py:362](../libs/core/langchain_core/tools/convert_docs.md)
- **Arguments**: `func`

#### `_tool_factory`

- **Type**: function
- **Description**: Function: _tool_factory
- **Line**: 251
- **Reference**: [libs/core/langchain_core/tools/convert.py:251](../libs/core/langchain_core/tools/convert_docs.md)
- **Arguments**: `dec_func`

#### `convert_runnable_to_tool`

- **Type**: function
- **Description**: Convert a Runnable into a BaseTool.

Args:
    runnable: The runnable to convert.
    args_schema: The schema for the tool's input arguments.
    name: The name of the tool.
    description: The descr
- **Line**: 397
- **Reference**: [libs/core/langchain_core/tools/convert.py:397](../libs/core/langchain_core/tools/convert_docs.md)
- **Arguments**: `runnable`, `args_schema`

#### `invoke_wrapper`

- **Type**: function
- **Description**: Function: invoke_wrapper
- **Line**: 265
- **Reference**: [libs/core/langchain_core/tools/convert.py:265](../libs/core/langchain_core/tools/convert_docs.md)
- **Arguments**: `callbacks`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.tools.base.ArgsSchema`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.ArgsSchema

#### `langchain_core.tools.base.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.BaseTool

#### `langchain_core.tools.simple.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.simple.Tool

#### `langchain_core.tools.structured.StructuredTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.structured.StructuredTool

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `ArgsSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `D214`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `D410`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `D411`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Documented`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Functions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Google`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Improper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Infer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `InputType`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Overrides`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Partial`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Precedence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Requirements`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Searches`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `StructuredTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Style`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Takes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py

#### `Triggered`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/convert.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
