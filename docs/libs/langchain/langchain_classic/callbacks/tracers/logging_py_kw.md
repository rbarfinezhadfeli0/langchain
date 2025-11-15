# Keywords: libs/langchain/langchain_classic/callbacks/tracers/logging.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/callbacks/tracers/logging.py`.

---

### Classs

#### `LoggingCallbackHandler`

- **Type**: class
- **Description**: Tracer that logs via the input Logger.
- **Line**: 13
- **Reference**: [libs/langchain/langchain_classic/callbacks/tracers/logging.py:13](../libs/langchain/langchain_classic/callbacks/tracers/logging_docs.md)
- **Methods**: `__init__`, `on_text`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the LoggingCallbackHandler.

Args:
    logger: the logger to use for logging
    log_level: the logging level (default: logging.INFO)
    extra: the extra context to log (default: None)
   
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/callbacks/tracers/logging.py:18](../libs/langchain/langchain_classic/callbacks/tracers/logging_docs.md)
- **Arguments**: `self`, `logger`, `log_level`, `extra`

#### `callback`

- **Type**: function
- **Description**: Function: callback
- **Line**: 35
- **Reference**: [libs/langchain/langchain_classic/callbacks/tracers/logging.py:35](../libs/langchain/langchain_classic/callbacks/tracers/logging_docs.md)
- **Arguments**: `text`

#### `on_text`

- **Type**: function
- **Description**: Function: on_text
- **Line**: 41
- **Reference**: [libs/langchain/langchain_classic/callbacks/tracers/logging.py:41](../libs/langchain/langchain_classic/callbacks/tracers/logging_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_core.exceptions.TracerException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.TracerException

#### `langchain_core.tracers.stdout.FunctionCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.stdout.FunctionCallbackHandler

#### `langchain_core.utils.input.get_bolded_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.get_bolded_text

#### `langchain_core.utils.input.get_colored_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.get_colored_text

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `FunctionCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `INFO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `Logger`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `TracerException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `_get_run`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `blue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `color`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `crumbs_str`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `function_callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `get_bolded_text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `get_breadcrumbs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `get_colored_text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `getattr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `level`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `log_level`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `log_method`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `logger`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `logging_callback_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `logs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `lower`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `parent_run_id`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `run_id`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `stdout`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `super`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py

#### `text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/tracers/logging.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
