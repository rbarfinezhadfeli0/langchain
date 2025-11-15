# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py`.

---

### Functions

#### `custom_description`

- **Type**: function
- **Description**: Generate a custom description.
- **Line**: 526
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:526](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `tool_call`, `state`, `runtime`

#### `mock_accept`

- **Type**: function
- **Description**: Function: mock_accept
- **Line**: 376
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:376](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `mock_capture_requests`

- **Type**: function
- **Description**: Function: mock_capture_requests
- **Line**: 554
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:554](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `request`

#### `mock_disallowed_action`

- **Type**: function
- **Description**: Function: mock_disallowed_action
- **Line**: 336
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:336](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `mock_edit`

- **Type**: function
- **Description**: Function: mock_edit
- **Line**: 102
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:102](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `mock_edit_responses`

- **Type**: function
- **Description**: Function: mock_edit_responses
- **Line**: 223
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:223](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `mock_edit_with_args`

- **Type**: function
- **Description**: Function: mock_edit_with_args
- **Line**: 271
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:271](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `mock_mixed_responses`

- **Type**: function
- **Description**: Function: mock_mixed_responses
- **Line**: 173
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:173](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `mock_response`

- **Type**: function
- **Description**: Function: mock_response
- **Line**: 137
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:137](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `mock_unknown`

- **Type**: function
- **Description**: Function: mock_unknown
- **Line**: 311
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:311](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: `requests`

#### `test_human_in_the_loop_middleware_boolean_configs`

- **Type**: function
- **Description**: Test HITL middleware with boolean tool configs.
- **Line**: 436
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:436](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_description_as_callable`

- **Type**: function
- **Description**: Test that description field accepts both string and callable.
- **Line**: 523
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:523](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_disallowed_action`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with action not allowed by tool config.
- **Line**: 322
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:322](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_edit_with_modified_args`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with edit action that includes modified args.
- **Line**: 258
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:258](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_initialization`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware initialization.
- **Line**: 15
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:15](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_interrupt_request_structure`

- **Type**: function
- **Description**: Test that interrupt requests are structured correctly.
- **Line**: 392
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:392](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_mixed_auto_approved_and_interrupt`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with mix of auto-approved and interrupt tools.
- **Line**: 360
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:360](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_multiple_tools_edit_responses`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with multiple tools and edit responses.
- **Line**: 204
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:204](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_multiple_tools_mixed_responses`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with multiple tools and mixed response types.
- **Line**: 154
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:154](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_no_interrupts_needed`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware when no interrupts are needed.
- **Line**: 29
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:29](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_sequence_mismatch`

- **Type**: function
- **Description**: Test that sequence mismatch in resume raises an error.
- **Line**: 485
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:485](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_single_tool_accept`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with single tool accept response.
- **Line**: 56
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:56](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_single_tool_edit`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with single tool edit response.
- **Line**: 90
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:90](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_single_tool_response`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with single tool response with custom message.
- **Line**: 124
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:124](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

#### `test_human_in_the_loop_middleware_unknown_response_type`

- **Type**: function
- **Description**: Test HumanInTheLoopMiddleware with unknown response type.
- **Line**: 299
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py:299](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop_docs.md)
- **Arguments**: 

### Imports

#### `langchain.agents.middleware.human_in_the_loop.Action`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.human_in_the_loop.Action

#### `langchain.agents.middleware.human_in_the_loop.HumanInTheLoopMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.human_in_the_loop.HumanInTheLoopMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `unittest.mock.patch`

- **Type**: import
- **Description**: Imported module or function: unittest.mock.patch

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Accepted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Decision`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Francisco`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `HITL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `HumanInTheLoopMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Second`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Static`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `Unexpected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `York`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `accepted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `accepts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `action_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `action_request`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `action_requests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `after_model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `ai_message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `allowed_decisions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `approve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `approved`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_human_in_the_loop.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
