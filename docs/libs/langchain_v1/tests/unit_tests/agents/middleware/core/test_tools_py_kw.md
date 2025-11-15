# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py`.

---

### Classs

#### `AdminState`

- **Type**: class
- **Description**: Class definition: AdminState
- **Line**: 153
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:153](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: 

#### `BadMiddleware`

- **Type**: class
- **Description**: Class definition: BadMiddleware
- **Line**: 119
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:119](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: `wrap_model_call`

#### `ConditionalToolMiddleware`

- **Type**: class
- **Description**: Class definition: ConditionalToolMiddleware
- **Line**: 156
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:156](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: `wrap_model_call`

#### `FirstMiddleware`

- **Type**: class
- **Description**: Class definition: FirstMiddleware
- **Line**: 239
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:239](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: `wrap_model_call`

#### `NoToolsMiddleware`

- **Type**: class
- **Description**: Class definition: NoToolsMiddleware
- **Line**: 196
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:196](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: `wrap_model_call`

#### `RequestCapturingMiddleware`

- **Type**: class
- **Description**: Class definition: RequestCapturingMiddleware
- **Line**: 29
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:29](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: `wrap_model_call`

#### `SecondMiddleware`

- **Type**: class
- **Description**: Class definition: SecondMiddleware
- **Line**: 250
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:250](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: `wrap_model_call`

#### `ToolFilteringMiddleware`

- **Type**: class
- **Description**: Class definition: ToolFilteringMiddleware
- **Line**: 75
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:75](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: `wrap_model_call`

#### `ToolProvidingMiddleware`

- **Type**: class
- **Description**: Class definition: ToolProvidingMiddleware
- **Line**: 293
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:293](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Methods**: 

### Functions

#### `admin_tool`

- **Type**: function
- **Description**: Admin-only tool.
- **Line**: 149
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:149](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `command`

#### `base_tool`

- **Type**: function
- **Description**: Base tool.
- **Line**: 284
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:284](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `calculator`

- **Type**: function
- **Description**: Calculate a mathematical expression.
- **Line**: 25
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:25](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `expression`

#### `known_tool`

- **Type**: function
- **Description**: A known tool.
- **Line**: 110
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:110](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `middleware_tool`

- **Type**: function
- **Description**: Tool provided by middleware.
- **Line**: 289
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:289](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `search`

- **Type**: function
- **Description**: Search for information.
- **Line**: 144
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:144](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `query`

#### `search_tool`

- **Type**: function
- **Description**: Search for information.
- **Line**: 20
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:20](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `query`

#### `some_tool`

- **Type**: function
- **Description**: Some tool.
- **Line**: 325
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:325](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `test_empty_tools_list_is_valid`

- **Type**: function
- **Description**: Test that middleware can set tools to an empty list.
- **Line**: 188
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:188](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `test_middleware_can_add_and_remove_tools`

- **Type**: function
- **Description**: Test that middleware can dynamically add/remove tools based on state.
- **Line**: 140
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:140](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `test_middleware_can_modify_tools`

- **Type**: function
- **Description**: Test that middleware can modify the list of tools in ModelRequest.
- **Line**: 57
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:57](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `test_middleware_with_additional_tools`

- **Type**: function
- **Description**: Test middleware that provides additional tools via tools attribute.
- **Line**: 280
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:280](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `test_model_request_tools_are_base_tools`

- **Type**: function
- **Description**: Test that ModelRequest.tools contains BaseTool objects.
- **Line**: 15
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:15](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `test_tool_node_not_accepted`

- **Type**: function
- **Description**: Test that passing a ToolNode instance to create_agent raises an error.
- **Line**: 321
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:321](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `test_tools_preserved_across_multiple_middleware`

- **Type**: function
- **Description**: Test that tool modifications by one middleware are visible to the next.
- **Line**: 220
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:220](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `test_unknown_tool_raises_error`

- **Type**: function
- **Description**: Test that using an unknown tool in ModelRequest raises a clear error.
- **Line**: 106
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:106](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: 

#### `tool_a`

- **Type**: function
- **Description**: Tool A.
- **Line**: 225
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:225](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `tool_b`

- **Type**: function
- **Description**: Tool B.
- **Line**: 230
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:230](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `tool_c`

- **Type**: function
- **Description**: Tool C.
- **Line**: 235
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:235](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `unknown_tool`

- **Type**: function
- **Description**: An unknown tool not passed to create_agent.
- **Line**: 115
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:115](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `input`

#### `wrap_model_call`

- **Type**: function
- **Description**: Function: wrap_model_call
- **Line**: 251
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py:251](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools_docs.md)
- **Arguments**: `self`, `request`, `handler`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langgraph.prebuilt.tool_node.ToolNode`

- **Type**: import
- **Description**: Imported module or function: langgraph.prebuilt.tool_node.ToolNode

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.agents.model.FakeToolCallingModel`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.agents.model.FakeToolCallingModel

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Admin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Results`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Second`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Some`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `ToolNode`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `admin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `bound`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
