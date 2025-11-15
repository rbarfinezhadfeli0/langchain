# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py`.

---

### Classs

#### `_TokenCountingChatModel`

- **Type**: class
- **Description**: Fake chat model that counts tokens deterministically for tests.
- **Line**: 21
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:21](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Methods**: `get_num_tokens_from_messages`

### Functions

#### `_count_content`

- **Type**: function
- **Description**: Function: _count_content
- **Line**: 40
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:40](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: `content`

#### `_count_message_tokens`

- **Type**: function
- **Description**: Function: _count_message_tokens
- **Line**: 32
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:32](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: `message`

#### `_fake_runtime`

- **Type**: function
- **Description**: Function: _fake_runtime
- **Line**: 234
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:234](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: 

#### `_make_state_and_request`

- **Type**: function
- **Description**: Function: _make_state_and_request
- **Line**: 50
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:50](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: `messages`

#### `get_num_tokens_from_messages`

- **Type**: function
- **Description**: Function: get_num_tokens_from_messages
- **Line**: 24
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:24](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: `self`, `messages`, `tools`

#### `mock_handler`

- **Type**: function
- **Description**: Function: mock_handler
- **Line**: 218
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:218](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: `req`

#### `test_clear_tool_outputs_and_inputs`

- **Type**: function
- **Description**: Function: test_clear_tool_outputs_and_inputs
- **Line**: 97
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:97](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: 

#### `test_exclude_tools_prevents_clearing`

- **Type**: function
- **Description**: Function: test_exclude_tools_prevents_clearing
- **Line**: 187
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:187](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: 

#### `test_no_edit_when_below_trigger`

- **Type**: function
- **Description**: Function: test_no_edit_when_below_trigger
- **Line**: 72
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:72](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: 

#### `test_respects_keep_last_tool_results`

- **Type**: function
- **Description**: Function: test_respects_keep_last_tool_results
- **Line**: 140
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py:140](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain.agents.middleware.context_editing.ClearToolUsesEdit`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.context_editing.ClearToolUsesEdit

#### `langchain.agents.middleware.context_editing.ContextEditingMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.context_editing.ContextEditingMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain_core.language_models.fake_chat_models.FakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.fake_chat_models.FakeChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.MessageLikeRepresentation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.MessageLikeRepresentation

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `typing.Iterable`

- **Type**: import
- **Description**: Imported module or function: typing.Iterable

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `ClearToolUsesEdit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `ContextEditingMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `FakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `MessageLikeRepresentation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `ai_message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `awrap_model_call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `calc`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `calc_call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `calc_tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `calculator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `call_id`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `clear_at_least`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `clear_tool_inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `cleared`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `cleared_ai`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `cleared_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `cleared_tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `cleared_tool_inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `clearing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py

#### `context_editing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_context_editing.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
