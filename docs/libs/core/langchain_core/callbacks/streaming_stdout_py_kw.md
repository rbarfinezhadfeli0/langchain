# Keywords: libs/core/langchain_core/callbacks/streaming_stdout.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/callbacks/streaming_stdout.py`.

---

### Classs

#### `StreamingStdOutCallbackHandler`

- **Type**: class
- **Description**: Callback handler for streaming. Only works with LLMs that support streaming.
- **Line**: 18
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:18](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Methods**: `on_llm_start`, `on_chat_model_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_chain_start`, `on_chain_end`, `on_chain_error`, `on_tool_start`, `on_agent_action`

### Functions

#### `on_agent_action`

- **Type**: function
- **Description**: Run on agent action.

Args:
    action: The agent action.
    **kwargs: Additional keyword arguments.
- **Line**: 111
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:111](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `action`

#### `on_agent_finish`

- **Type**: function
- **Description**: Run on the agent end.

Args:
    finish: The agent finish.
    **kwargs: Additional keyword arguments.
- **Line**: 143
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:143](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `finish`

#### `on_chain_end`

- **Type**: function
- **Description**: Run when a chain ends running.

Args:
    outputs: The outputs of the chain.
    **kwargs: Additional keyword arguments.
- **Line**: 84
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:84](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `outputs`

#### `on_chain_error`

- **Type**: function
- **Description**: Run when chain errors.

Args:
    error: The error that occurred.
    **kwargs: Additional keyword arguments.
- **Line**: 92
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:92](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `error`

#### `on_chain_start`

- **Type**: function
- **Description**: Run when a chain starts running.

Args:
    serialized: The serialized chain.
    inputs: The inputs to the chain.
    **kwargs: Additional keyword arguments.
- **Line**: 73
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:73](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `serialized`, `inputs`

#### `on_chat_model_start`

- **Type**: function
- **Description**: Run when LLM starts running.

Args:
    serialized: The serialized LLM.
    messages: The messages to run.
    **kwargs: Additional keyword arguments.
- **Line**: 32
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:32](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `serialized`, `messages`

#### `on_llm_end`

- **Type**: function
- **Description**: Run when LLM ends running.

Args:
    response: The response from the LLM.
    **kwargs: Additional keyword arguments.
- **Line**: 57
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:57](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `response`

#### `on_llm_error`

- **Type**: function
- **Description**: Run when LLM errors.

Args:
    error: The error that occurred.
    **kwargs: Additional keyword arguments.
- **Line**: 65
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:65](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `error`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Run on new LLM token. Only available when streaming is enabled.

Args:
    token: The new token.
    **kwargs: Additional keyword arguments.
- **Line**: 47
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:47](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `token`

#### `on_llm_start`

- **Type**: function
- **Description**: Run when LLM starts running.

Args:
    serialized: The serialized LLM.
    prompts: The prompts to run.
    **kwargs: Additional keyword arguments.
- **Line**: 21
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:21](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `serialized`, `prompts`

#### `on_text`

- **Type**: function
- **Description**: Run on an arbitrary text.

Args:
    text: The text to print.
    **kwargs: Additional keyword arguments.
- **Line**: 135
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:135](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `text`

#### `on_tool_end`

- **Type**: function
- **Description**: Run when tool ends running.

Args:
    output: The output of the tool.
    **kwargs: Additional keyword arguments.
- **Line**: 119
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:119](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `output`

#### `on_tool_error`

- **Type**: function
- **Description**: Run when tool errors.

Args:
    error: The error that occurred.
    **kwargs: Additional keyword arguments.
- **Line**: 127
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:127](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `error`

#### `on_tool_start`

- **Type**: function
- **Description**: Run when the tool starts running.

Args:
    serialized: The serialized tool.
    input_str: The input string.
    **kwargs: Additional keyword arguments.
- **Line**: 100
- **Reference**: [libs/core/langchain_core/callbacks/streaming_stdout.py:100](../libs/core/langchain_core/callbacks/streaming_stdout_docs.md)
- **Arguments**: `self`, `serialized`, `input_str`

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

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `sys`

- **Type**: import
- **Description**: Imported module or function: sys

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
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `Handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `enabled`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `finish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `flush`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `input_str`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `occurred`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `outputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `prompts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py

#### `response`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/streaming_stdout.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
