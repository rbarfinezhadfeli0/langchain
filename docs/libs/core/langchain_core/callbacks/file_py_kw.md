# Keywords: libs/core/langchain_core/callbacks/file.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/callbacks/file.py`.

---

### Classs

#### `FileCallbackHandler`

- **Type**: class
- **Description**: Callback Handler that writes to a file.

This handler supports both context manager usage (recommended) and direct
instantiation (deprecated) for backwards compatibility.

Examples:
    Using as a con
- **Line**: 21
- **Reference**: [libs/core/langchain_core/callbacks/file.py:21](../libs/core/langchain_core/callbacks/file_docs.md)
- **Methods**: `__init__`, `__enter__`, `__exit__`, `__del__`, `close`, `_write`, `on_chain_start`, `on_chain_end`, `on_agent_action`, `on_tool_end`

### Functions

#### `__del__`

- **Type**: function
- **Description**: Destructor to cleanup when done.
- **Line**: 110
- **Reference**: [libs/core/langchain_core/callbacks/file.py:110](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`

#### `__enter__`

- **Type**: function
- **Description**: Enter the context manager.

Returns:
    The FileCallbackHandler instance.

!!! note
    The file is already opened in `__init__`, so this just marks that
    the handler is being used as a context ma
- **Line**: 80
- **Reference**: [libs/core/langchain_core/callbacks/file.py:80](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`

#### `__exit__`

- **Type**: function
- **Description**: Exit the context manager and close the file.

Args:
    exc_type: Exception type if an exception occurred.
    exc_val: Exception value if an exception occurred.
    exc_tb: Exception traceback if an 
- **Line**: 94
- **Reference**: [libs/core/langchain_core/callbacks/file.py:94](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `exc_type`, `exc_val`, `exc_tb`

#### `__init__`

- **Type**: function
- **Description**: Initialize the file callback handler.

Args:
    filename: Path to the output file.
    mode: File open mode (e.g., `'w'`, `'a'`, `'x'`). Defaults to `'a'`.
    color: Default text color for output.
- **Line**: 59
- **Reference**: [libs/core/langchain_core/callbacks/file.py:59](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `filename`, `mode`, `color`

#### `_write`

- **Type**: function
- **Description**: Write text to the file with deprecation warning if needed.

Args:
    text: The text to write to the file.
    color: Optional color for the text. Defaults to `self.color`.
    end: String appended af
- **Line**: 124
- **Reference**: [libs/core/langchain_core/callbacks/file.py:124](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `text`, `color`, `end`

#### `close`

- **Type**: function
- **Description**: Close the file if it's open.

This method is safe to call multiple times and will only close
the file if it's currently open.
- **Line**: 114
- **Reference**: [libs/core/langchain_core/callbacks/file.py:114](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`

#### `on_agent_action`

- **Type**: function
- **Description**: Handle agent action by writing the action log.

Args:
    action: The agent action containing the log to write.
    color: Color override for this specific output. If `None`, uses
        `self.color`
- **Line**: 192
- **Reference**: [libs/core/langchain_core/callbacks/file.py:192](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `action`, `color`

#### `on_agent_finish`

- **Type**: function
- **Description**: Handle agent finish by writing the finish log.

Args:
    finish: The agent finish object containing the log to write.
    color: Color override for this specific output. If `None`, uses
        `self
- **Line**: 249
- **Reference**: [libs/core/langchain_core/callbacks/file.py:249](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `finish`, `color`

#### `on_chain_end`

- **Type**: function
- **Description**: Print that we finished a chain.

Args:
    outputs: The outputs of the chain.
    **kwargs: Additional keyword arguments.
- **Line**: 181
- **Reference**: [libs/core/langchain_core/callbacks/file.py:181](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `outputs`

#### `on_chain_start`

- **Type**: function
- **Description**: Print that we are entering a chain.

Args:
    serialized: The serialized chain information.
    inputs: The inputs to the chain.
    **kwargs: Additional keyword arguments that may contain `'name'`.
- **Line**: 162
- **Reference**: [libs/core/langchain_core/callbacks/file.py:162](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `serialized`, `inputs`

#### `on_text`

- **Type**: function
- **Description**: Handle text output.

Args:
    text: The text to write.
    color: Color override for this specific output. If `None`, uses
        `self.color`.
    end: String appended after the text.
    **kwargs:
- **Line**: 233
- **Reference**: [libs/core/langchain_core/callbacks/file.py:233](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `text`, `color`, `end`

#### `on_tool_end`

- **Type**: function
- **Description**: Handle tool end by writing the output with optional prefixes.

Args:
    output: The tool output to write.
    color: Color override for this specific output. If `None`, uses
        `self.color`.
   
- **Line**: 207
- **Reference**: [libs/core/langchain_core/callbacks/file.py:207](../libs/core/langchain_core/callbacks/file_docs.md)
- **Arguments**: `self`, `output`, `color`, `observation_prefix`, `llm_prefix`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core._api.warn_deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.warn_deprecated

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.callbacks.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackHandler

#### `langchain_core.utils.input.print_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.print_text

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.TextIO`

- **Type**: import
- **Description**: Imported module or function: typing.TextIO

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Close`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Color`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Destructor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Direct`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Enter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Entering`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Exit`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Explicit`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `File`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Finished`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Open`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `PLW0603`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `SIM115`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `TextIO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Using`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `Write`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `_file_opened_in_context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/file.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
