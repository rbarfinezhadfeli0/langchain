# Keywords: libs/core/langchain_core/callbacks/stdout.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/callbacks/stdout.py`.

---

### Classs

#### `StdOutCallbackHandler`

- **Type**: class
- **Description**: Callback Handler that prints to std out.
- **Line**: 16
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:16](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Methods**: `__init__`, `on_chain_start`, `on_chain_end`, `on_agent_action`, `on_tool_end`, `on_text`, `on_agent_finish`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize callback handler.

Args:
    color: The color to use for the text.
- **Line**: 19
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:19](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Arguments**: `self`, `color`

#### `on_agent_action`

- **Type**: function
- **Description**: Run on agent action.

Args:
    action: The agent action.
    color: The color to use for the text.
    **kwargs: Additional keyword arguments.
- **Line**: 57
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:57](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Arguments**: `self`, `action`, `color`

#### `on_agent_finish`

- **Type**: function
- **Description**: Run on the agent end.

Args:
    finish: The agent finish.
    color: The color to use for the text.
    **kwargs: Additional keyword arguments.
- **Line**: 113
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:113](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Arguments**: `self`, `finish`, `color`

#### `on_chain_end`

- **Type**: function
- **Description**: Print out that we finished a chain.

Args:
    outputs: The outputs of the chain.
    **kwargs: Additional keyword arguments.
- **Line**: 47
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:47](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Arguments**: `self`, `outputs`

#### `on_chain_start`

- **Type**: function
- **Description**: Print out that we are entering a chain.

Args:
    serialized: The serialized chain.
    inputs: The inputs to the chain.
    **kwargs: Additional keyword arguments.
- **Line**: 28
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:28](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Arguments**: `self`, `serialized`, `inputs`

#### `on_text`

- **Type**: function
- **Description**: Run when the agent ends.

Args:
    text: The text to print.
    color: The color to use for the text.
    end: The end character to use.
    **kwargs: Additional keyword arguments.
- **Line**: 95
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:95](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Arguments**: `self`, `text`, `color`, `end`

#### `on_tool_end`

- **Type**: function
- **Description**: If not the final action, print out observation.

Args:
    output: The output to print.
    color: The color to use for the text.
    observation_prefix: The observation prefix.
    llm_prefix: The LL
- **Line**: 70
- **Reference**: [libs/core/langchain_core/callbacks/stdout.py:70](../libs/core/langchain_core/callbacks/stdout_docs.md)
- **Arguments**: `self`, `output`, `color`, `observation_prefix`, `llm_prefix`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.callbacks.base.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.base.BaseCallbackHandler

#### `langchain_core.utils.print_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.print_text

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
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `Entering`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `Finished`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `Handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `Print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `character`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `color`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `entering`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `final`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `finish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `finished`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `llm_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `noqa`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `observation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `observation_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `outputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py

#### `prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/stdout.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
