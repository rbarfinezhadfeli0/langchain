# Keywords: libs/partners/openai/langchain_openai/middleware/openai_moderation.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/langchain_openai/middleware/openai_moderation.py`.

---

### Classs

#### `OpenAIModerationError`

- **Type**: class
- **Description**: Raised when OpenAI flags content and `exit_behavior` is set to ``"error"``.
- **Line**: 24
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:24](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Methods**: `__init__`

#### `OpenAIModerationMiddleware`

- **Type**: class
- **Description**: Moderate agent traffic using OpenAI's moderation endpoint.
- **Line**: 49
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:49](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Methods**: `__init__`, `before_model`, `after_model`, `_moderate_inputs`, `_moderate_output`, `_moderate_tool_messages`, `_moderate_user_message`, `_apply_violation`, `_moderate`, `_build_client`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create the middleware instance.

Args:
    model: OpenAI moderation model to use.
    check_input: Whether to check user input messages.
    check_output: Whether to check model output messages.
    c
- **Line**: 52
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:52](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`

#### `_apply_violation`

- **Type**: function
- **Description**: Function: _apply_violation
- **Line**: 386
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:386](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `messages`

#### `_build_async_client`

- **Type**: function
- **Description**: Function: _build_async_client
- **Line**: 436
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:436](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`

#### `_build_client`

- **Type**: function
- **Description**: Function: _build_client
- **Line**: 432
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:432](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`

#### `_extract_text`

- **Type**: function
- **Description**: Function: _extract_text
- **Line**: 471
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:471](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `message`

#### `_find_last_index`

- **Type**: function
- **Description**: Function: _find_last_index
- **Line**: 463
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:463](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `messages`, `message_type`

#### `_format_violation_message`

- **Type**: function
- **Description**: Function: _format_violation_message
- **Line**: 440
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:440](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `content`, `result`

#### `_moderate`

- **Type**: function
- **Description**: Function: _moderate
- **Line**: 418
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:418](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `text`

#### `_moderate_inputs`

- **Type**: function
- **Description**: Function: _moderate_inputs
- **Line**: 178
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:178](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `messages`

#### `_moderate_output`

- **Type**: function
- **Description**: Function: _moderate_output
- **Line**: 232
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:232](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `messages`

#### `_moderate_tool_messages`

- **Type**: function
- **Description**: Function: _moderate_tool_messages
- **Line**: 272
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:272](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `messages`

#### `_moderate_user_message`

- **Type**: function
- **Description**: Function: _moderate_user_message
- **Line**: 346
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:346](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `messages`

#### `after_model`

- **Type**: function
- **Description**: Moderate model output after the model is called.

Args:
    state: Current agent state containing messages.
    runtime: Agent runtime context.

Returns:
    Updated state with moderated messages, or 
- **Line**: 113
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:113](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `state`, `runtime`

#### `before_model`

- **Type**: function
- **Description**: Moderate user input and tool results before the model is called.

Args:
    state: Current agent state containing messages.
    runtime: Agent runtime context.

Returns:
    Updated state with moderat
- **Line**: 91
- **Reference**: [libs/partners/openai/langchain_openai/middleware/openai_moderation.py:91](../libs/partners/openai/langchain_openai/middleware/openai_moderation_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.types.hook_config`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.hook_config

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `openai.AsyncOpenAI`

- **Type**: import
- **Description**: Imported module or function: openai.AsyncOpenAI

#### `openai.OpenAI`

- **Type**: import
- **Description**: Imported module or function: openai.OpenAI

#### `openai.types.Moderation`

- **Type**: import
- **Description**: Imported module or function: openai.types.Moderation

#### `openai.types.ModerationModel`

- **Type**: import
- **Description**: Imported module or function: openai.types.ModerationModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `AsyncOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Moderate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Moderation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `ModerationModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Raised`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Updated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `ViolationStage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `_amoderate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `_amoderate_inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `_amoderate_output`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `_amoderate_tool_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `_amoderate_user_message`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `_async_client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `_client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `aafter_model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `abefore_model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `ai_message`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/middleware/openai_moderation.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
