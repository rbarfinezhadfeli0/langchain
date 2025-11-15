# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py`.

---

### Functions

#### `_fake_runtime`

- **Type**: function
- **Description**: Function: _fake_runtime
- **Line**: 25
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:25](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `_make_request`

- **Type**: function
- **Description**: Create a minimal ModelRequest for testing.
- **Line**: 29
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:29](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: `system_prompt`

#### `mock_handler`

- **Type**: function
- **Description**: Function: mock_handler
- **Line**: 238
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:238](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: `req`

#### `test_adds_system_prompt_when_none_exists`

- **Type**: function
- **Description**: Test that middleware adds system prompt when request has none.
- **Line**: 81
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:81](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_appends_to_existing_system_prompt`

- **Type**: function
- **Description**: Test that middleware appends to existing system prompt.
- **Line**: 96
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:96](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_custom_system_prompt`

- **Type**: function
- **Description**: Test that middleware uses custom system prompt.
- **Line**: 149
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:149](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_custom_tool_description`

- **Type**: function
- **Description**: Test that middleware uses custom tool description.
- **Line**: 193
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:193](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_has_write_todos_tool`

- **Type**: function
- **Description**: Test that middleware registers the write_todos tool.
- **Line**: 58
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:58](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_agent_creation_with_middleware`

- **Type**: function
- **Description**: Test that an agent can be created with the planning middleware.
- **Line**: 309
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:309](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_custom_system_prompt`

- **Type**: function
- **Description**: Test that TodoListMiddleware can be initialized with custom system prompt.
- **Line**: 164
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:164](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_custom_system_prompt_and_tool_description`

- **Type**: function
- **Description**: Test that TodoListMiddleware can be initialized with both custom prompts.
- **Line**: 213
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:213](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_custom_system_prompt_in_agent`

- **Type**: function
- **Description**: Test that custom tool executes correctly in an agent.
- **Line**: 357
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:357](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_custom_tool_description`

- **Type**: function
- **Description**: Test that TodoListMiddleware can be initialized with custom tool description.
- **Line**: 203
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:203](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_default_prompts`

- **Type**: function
- **Description**: Test that TodoListMiddleware uses default prompts when none provided.
- **Line**: 67
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:67](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_initialization`

- **Type**: function
- **Description**: Test that TodoListMiddleware initializes correctly.
- **Line**: 50
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:50](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: 

#### `test_todo_middleware_on_model_call`

- **Type**: function
- **Description**: Test that wrap_model_call handles system prompts correctly.
- **Line**: 121
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:121](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: `original_prompt`, `expected_prompt_prefix`

#### `test_todo_middleware_write_todos_tool_execution`

- **Type**: function
- **Description**: Test that the write_todos tool executes correctly.
- **Line**: 277
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:277](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: `todos`, `expected_message`

#### `test_todo_middleware_write_todos_tool_validation_errors`

- **Type**: function
- **Description**: Test that the write_todos tool rejects invalid input.
- **Line**: 297
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py:297](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo_docs.md)
- **Arguments**: `invalid_todos`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.todo.PlanningState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.todo.PlanningState

#### `langchain.agents.middleware.todo.TodoListMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.todo.TodoListMiddleware

#### `langchain.agents.middleware.todo.WRITE_TODOS_SYSTEM_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.todo.WRITE_TODOS_SYSTEM_PROMPT

#### `langchain.agents.middleware.todo.WRITE_TODOS_TOOL_DESCRIPTION`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.todo.WRITE_TODOS_TOOL_DESCRIPTION

#### `langchain.agents.middleware.todo.write_todos`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.todo.write_todos

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain_core.language_models.fake_chat_models.GenericFakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.fake_chat_models.GenericFakeChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `model.FakeToolCallingModel`

- **Type**: import
- **Description**: Imported module or function: model.FakeToolCallingModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Original`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `PlanningState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Synchronous`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `System`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Task`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `TodoListMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Updated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `adds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `appends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `awrap_model_call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `complete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `completed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_todo.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
