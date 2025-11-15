# Keywords: libs/core/langchain_core/tracers/stdout.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/stdout.py`.

---

### Classs

#### `ConsoleCallbackHandler`

- **Type**: class
- **Description**: Tracer that prints to the console.
- **Line**: 195
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:195](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Methods**: `__init__`

#### `FunctionCallbackHandler`

- **Type**: class
- **Description**: Tracer that calls a function with a single str parameter.
- **Line**: 48
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:48](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Methods**: `__init__`, `_persist_run`, `get_parents`, `get_breadcrumbs`, `_on_chain_start`, `_on_chain_end`, `_on_chain_error`, `_on_llm_start`, `_on_llm_end`, `_on_llm_error`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a ConsoleCallbackHandler.
- **Line**: 200
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:200](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`

#### `_on_chain_end`

- **Type**: function
- **Description**: Function: _on_chain_end
- **Line**: 111
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:111](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chain_error`

- **Type**: function
- **Description**: Function: _on_chain_error
- **Line**: 122
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:122](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chain_start`

- **Type**: function
- **Description**: Function: _on_chain_start
- **Line**: 102
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:102](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_end`

- **Type**: function
- **Description**: Function: _on_llm_end
- **Line**: 146
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:146](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_error`

- **Type**: function
- **Description**: Function: _on_llm_error
- **Line**: 156
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:156](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_start`

- **Type**: function
- **Description**: Function: _on_llm_start
- **Line**: 133
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:133](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_end`

- **Type**: function
- **Description**: Function: _on_tool_end
- **Line**: 174
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:174](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_error`

- **Type**: function
- **Description**: Function: _on_tool_error
- **Line**: 185
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:185](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_start`

- **Type**: function
- **Description**: Function: _on_tool_start
- **Line**: 166
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:166](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run`

- **Type**: function
- **Description**: Function: _persist_run
- **Line**: 63
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:63](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `elapsed`

- **Type**: function
- **Description**: Get the elapsed time of a run.

Args:
    run: any object with a start_time and end_time attribute.

Returns:
    A string with the elapsed time in seconds or
        milliseconds if time is less than
- **Line**: 30
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:30](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `run`

#### `get_breadcrumbs`

- **Type**: function
- **Description**: Get the breadcrumbs of a run.

Args:
    run: The run to get the breadcrumbs of.

Returns:
    A string with the breadcrumbs of the run.
- **Line**: 86
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:86](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `get_parents`

- **Type**: function
- **Description**: Get the parents of a run.

Args:
    run: The run to get the parents of.

Returns:
    A list of parent runs.
- **Line**: 66
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:66](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `self`, `run`

#### `try_json_stringify`

- **Type**: function
- **Description**: Try to stringify an object to JSON.

Args:
    obj: Object to stringify.
    fallback: Fallback string to return if the object cannot be stringified.

Returns:
    A JSON string if the object can be s
- **Line**: 14
- **Reference**: [libs/core/langchain_core/tracers/stdout.py:14](../libs/core/langchain_core/tracers/stdout_docs.md)
- **Arguments**: `obj`, `fallback`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.tracers.base.BaseTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.base.BaseTracer

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `langchain_core.utils.input.get_bolded_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.get_bolded_text

#### `langchain_core.utils.input.get_colored_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.get_colored_text

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Entering`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Exiting`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Fallback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Object`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `Tracers`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `blue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `breadcrumbs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `capitalize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `color`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `console`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `console_callback_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `crumbs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `current_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `dumps`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `elapsed_time`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `end_time`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `ensure_ascii`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `enumerate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `errored`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `fallback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `function_callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py

#### `function_callback_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/stdout.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
