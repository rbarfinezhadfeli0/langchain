# Keywords: libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py`.

---

### Functions

#### `normal_tool`

- **Type**: function
- **Description**: A normal tool without return_direct.
- **Line**: 60
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py:60](../libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph_docs.md)
- **Arguments**: `input_string`

#### `return_direct_tool`

- **Type**: function
- **Description**: A tool with return_direct=True.
- **Line**: 55
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py:55](../libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph_docs.md)
- **Arguments**: `input_string`

#### `test_agent_graph_with_mixed_tools`

- **Type**: function
- **Description**: Test that graph with mixed tools (some return_direct, some not) has correct edges.
- **Line**: 51
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py:51](../libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph_docs.md)
- **Arguments**: `snapshot`

#### `test_agent_graph_with_return_direct_tool`

- **Type**: function
- **Description**: Test that graph WITH return_direct tools has correct edge from tools to end.
- **Line**: 31
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py:31](../libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph_docs.md)
- **Arguments**: `snapshot`

#### `test_agent_graph_without_return_direct_tools`

- **Type**: function
- **Description**: Test that graph WITHOUT return_direct tools does NOT have edge from tools to end.
- **Line**: 11
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py:11](../libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph_docs.md)
- **Arguments**: `snapshot`

### Imports

#### `langchain.agents.factory.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory.create_agent

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `model.FakeToolCallingModel`

- **Type**: import
- **Description**: Imported module or function: model.FakeToolCallingModel

#### `syrupy.assertion.SnapshotAssertion`

- **Type**: import
- **Description**: Imported module or function: syrupy.assertion.SnapshotAssertion

### Identifiers

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `SHOULD`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `SnapshotAssertion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `WITH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `WITHOUT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `__end__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `assertion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `correct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `create_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `diagram`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `draw_mermaid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `edge`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `edges`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `get_graph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `graph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `helpful`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `include`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `input_string`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `least`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `mermaid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `mermaid_diagram`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `mixed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `normal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `return_direct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `snapshot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `some`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `structure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `syrupy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `system_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `that`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

#### `tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
