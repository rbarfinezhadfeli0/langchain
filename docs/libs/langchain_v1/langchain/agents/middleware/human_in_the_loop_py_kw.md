# Keywords: libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py`.

---

### Classs

#### `Action`

- **Type**: class
- **Description**: Represents an action with a name and args.
- **Line**: 13
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:13](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `ActionRequest`

- **Type**: class
- **Description**: Represents an action request with a name, args, and description.
- **Line**: 23
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:23](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `ApproveDecision`

- **Type**: class
- **Description**: Response when a human approves the action.
- **Line**: 62
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:62](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `EditDecision`

- **Type**: class
- **Description**: Response when a human edits the action.
- **Line**: 69
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:69](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `HITLRequest`

- **Type**: class
- **Description**: Request for human feedback on a sequence of actions requested by a model.
- **Line**: 52
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:52](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `HITLResponse`

- **Type**: class
- **Description**: Response payload for a HITLRequest.
- **Line**: 95
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:95](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `HumanInTheLoopMiddleware`

- **Type**: class
- **Description**: Human in the loop middleware.
- **Line**: 159
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:159](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: `__init__`, `_create_action_and_config`, `_process_decision`, `after_model`

#### `InterruptOnConfig`

- **Type**: class
- **Description**: Configuration for an action requiring human in the loop.

This is the configuration format used in the `HumanInTheLoopMiddleware.__init__`
method.
- **Line**: 110
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:110](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `RejectDecision`

- **Type**: class
- **Description**: Response when a human rejects the action.
- **Line**: 82
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:82](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `ReviewConfig`

- **Type**: class
- **Description**: Policy for reviewing a HITL request.
- **Line**: 39
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:39](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: 

#### `_DescriptionFactory`

- **Type**: class
- **Description**: Callable that generates a description for a tool call.
- **Line**: 102
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:102](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Methods**: `__call__`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Generate a description for a tool call.
- **Line**: 105
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:105](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Arguments**: `self`, `tool_call`, `state`, `runtime`

#### `__init__`

- **Type**: function
- **Description**: Initialize the human in the loop middleware.

Args:
    interrupt_on: Mapping of tool name to allowed actions.

        If a tool doesn't have an entry, it's auto-approved by default.

        * `True
- **Line**: 162
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:162](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Arguments**: `self`, `interrupt_on`

#### `_create_action_and_config`

- **Type**: function
- **Description**: Create an ActionRequest and ReviewConfig for a tool call.
- **Line**: 202
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:202](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Arguments**: `self`, `tool_call`, `config`, `state`, `runtime`

#### `_process_decision`

- **Type**: function
- **Description**: Process a single decision and return the revised tool call and optional tool message.
- **Line**: 238
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:238](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Arguments**: `self`, `decision`, `tool_call`, `config`

#### `after_model`

- **Type**: function
- **Description**: Trigger interrupt flows for relevant tool calls after an `AIMessage`.
- **Line**: 280
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py:280](../libs/langchain_v1/langchain/agents/middleware/human_in_the_loop_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `langgraph.types.interrupt`

- **Type**: import
- **Description**: Imported module or function: langgraph.types.interrupt

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Decision`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `DecisionType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Dynamic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Edited`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `HITL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Policy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Represents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Request`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Review`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Send`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Separate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Static`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `ToolConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Trigger`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Unexpected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/human_in_the_loop.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
