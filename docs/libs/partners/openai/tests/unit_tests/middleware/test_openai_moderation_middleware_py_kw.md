# Keywords: libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py`.

---

### Classs

#### `StubModerationMiddleware`

- **Type**: class
- **Description**: Override OpenAI calls with deterministic fixtures.
- **Line**: 78
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:78](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Methods**: `__init__`, `_moderate`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 81
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:81](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: `self`, `decisions`

#### `_moderate`

- **Type**: function
- **Description**: Function: _moderate
- **Line**: 85
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:85](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: `self`, `text`

#### `flagged_result`

- **Type**: function
- **Description**: Function: flagged_result
- **Line**: 70
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:70](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: 

#### `make_state`

- **Type**: function
- **Description**: Function: make_state
- **Line**: 92
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:92](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: `messages`

#### `test_after_model_replaces_flagged_message`

- **Type**: function
- **Description**: Function: test_after_model_replaces_flagged_message
- **Line**: 148
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:148](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: 

#### `test_before_model_allows_clean_input`

- **Type**: function
- **Description**: Function: test_before_model_allows_clean_input
- **Line**: 98
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:98](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: 

#### `test_before_model_errors_on_flagged_input`

- **Type**: function
- **Description**: Function: test_before_model_errors_on_flagged_input
- **Line**: 105
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:105](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: 

#### `test_before_model_jump_on_end_behavior`

- **Type**: function
- **Description**: Function: test_before_model_jump_on_end_behavior
- **Line**: 118
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:118](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: 

#### `test_custom_violation_message_template`

- **Type**: function
- **Description**: Function: test_custom_violation_message_template
- **Line**: 133
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:133](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: 

#### `test_tool_messages_are_moderated_when_enabled`

- **Type**: function
- **Description**: Function: test_tool_messages_are_moderated_when_enabled
- **Line**: 162
- **Reference**: [libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py:162](../libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `copy.deepcopy`

- **Type**: import
- **Description**: Imported module or function: copy.deepcopy

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_openai.middleware.openai_moderation.OpenAIModerationError`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.middleware.openai_moderation.OpenAIModerationError

#### `langchain_openai.middleware.openai_moderation.OpenAIModerationMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.middleware.openai_moderation.OpenAIModerationMiddleware

#### `openai.types.moderation.Moderation`

- **Type**: import
- **Description**: Imported module or function: openai.types.moderation.Moderation

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `unittest.mock.Mock`

- **Type**: import
- **Description**: Imported module or function: unittest.mock.Mock

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `Moderation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `OpenAIModerationError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `OpenAIModerationMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `Policy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `_amoderate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `_decisions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `abefore_model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `after_model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `ai_message`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `asyncio`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `before_model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `categories`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `category_applied_input_types`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `category_scores`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `check_tool_results`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `copy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `dangerous`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `decisions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `deepcopy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `deterministic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `exit_behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `fixtures`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `flagged`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py

#### `flagged_data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/middleware/test_openai_moderation_middleware.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
