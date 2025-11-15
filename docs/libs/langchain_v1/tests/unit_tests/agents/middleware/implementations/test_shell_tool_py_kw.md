# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py`.

---

### Classs

#### `DummySession`

- **Type**: class
- **Description**: Class definition: DummySession
- **Line**: 160
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py:160](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool_docs.md)
- **Methods**: `__init__`, `stop`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 161
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py:161](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool_docs.md)
- **Arguments**: `self`

#### `_empty_state`

- **Type**: function
- **Description**: Function: _empty_state
- **Line**: 23
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py:23](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool_docs.md)
- **Arguments**: 

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `gc`

- **Type**: import
- **Description**: Imported module or function: gc

#### `langchain.agents.middleware.shell_tool.HostExecutionPolicy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.HostExecutionPolicy

#### `langchain.agents.middleware.shell_tool.RedactionRule`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.RedactionRule

#### `langchain.agents.middleware.shell_tool.ShellToolMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.ShellToolMiddleware

#### `langchain.agents.middleware.shell_tool._SessionResources`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool._SessionResources

#### `langchain.agents.middleware.shell_tool._ShellToolInput`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool._ShellToolInput

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_core.tools.base.ToolException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.base.ToolException

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `BOOL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Clean`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Contact`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Drop`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Exit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `HostExecutionPolicy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Neither`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `RedactionRule`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `ShellToolMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Simulate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Startup`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `State`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `TemporaryDirectory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `ToolException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Tuple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Valid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `_finalizer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `_get_or_create_resources`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `_run_shell_tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `_startup_commands`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `aafter_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `abefore_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `after_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_shell_tool.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
