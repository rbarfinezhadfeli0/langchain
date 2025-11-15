# Keywords: libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py`.

---

### Functions

#### `_get_model`

- **Type**: function
- **Description**: Get chat model for the specified provider.
- **Line**: 15
- **Reference**: [libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py:15](../libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration_docs.md)
- **Arguments**: `provider`

#### `custom_greeting`

- **Type**: function
- **Description**: Greet someone by name.
- **Line**: 120
- **Reference**: [libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py:120](../libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration_docs.md)
- **Arguments**: `name`

#### `test_shell_session_persistence`

- **Type**: function
- **Description**: Test shell session state persists across multiple tool calls.
- **Line**: 55
- **Reference**: [libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py:55](../libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration_docs.md)
- **Arguments**: `tmp_path`

#### `test_shell_tool_basic_execution`

- **Type**: function
- **Description**: Test basic shell command execution across different models.
- **Line**: 31
- **Reference**: [libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py:31](../libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration_docs.md)
- **Arguments**: `tmp_path`, `provider`

#### `test_shell_tool_error_handling`

- **Type**: function
- **Description**: Test shell tool captures command errors.
- **Line**: 82
- **Reference**: [libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py:82](../libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration_docs.md)
- **Arguments**: `tmp_path`

#### `test_shell_tool_with_custom_tools`

- **Type**: function
- **Description**: Test shell tool works alongside custom tools.
- **Line**: 113
- **Reference**: [libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py:113](../libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration_docs.md)
- **Arguments**: `tmp_path`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain.agents.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.create_agent

#### `langchain.agents.middleware.shell_tool.ShellToolMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.ShellToolMiddleware

#### `langchain_anthropic.ChatAnthropic`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.ChatAnthropic

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langchain_openai.ChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.ChatOpenAI

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Alice`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Environment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Greet`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Integration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Shell`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `ShellToolMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Then`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `Unknown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `alongside`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `captured`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `captures`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `claude`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `create_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `echo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py

#### `execution`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/integration_tests/agents/middleware/test_shell_tool_integration.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
