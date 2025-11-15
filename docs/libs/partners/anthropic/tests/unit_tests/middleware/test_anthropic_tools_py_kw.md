# Keywords: libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py`.

---

### Classs

#### `TestFileOperations`

- **Type**: class
- **Description**: Test file operation implementations via wrap_tool_call.
- **Line**: 101
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:101](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Methods**: `test_view_operation`, `test_create_operation`, `test_path_prefix_enforcement`, `test_memories_prefix_enforcement`, `test_str_replace_operation`, `test_insert_operation`, `test_delete_operation`, `test_rename_operation`

#### `TestMemoryMiddleware`

- **Type**: class
- **Description**: Test memory middleware functionality.
- **Line**: 82
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:82](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Methods**: `test_middleware_initialization`, `test_custom_system_prompt`

#### `TestPathValidation`

- **Type**: class
- **Description**: Test path validation and security.
- **Line**: 15
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:15](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Methods**: `test_basic_path_normalization`, `test_path_traversal_blocked`, `test_allowed_prefixes`, `test_memories_prefix`

#### `TestTextEditorMiddleware`

- **Type**: class
- **Description**: Test text editor middleware functionality.
- **Line**: 64
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:64](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Methods**: `test_middleware_initialization`

### Functions

#### `test_allowed_prefixes`

- **Type**: function
- **Description**: Test path prefix validation.
- **Line**: 36
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:36](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_basic_path_normalization`

- **Type**: function
- **Description**: Test basic path normalization.
- **Line**: 18
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:18](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_create_operation`

- **Type**: function
- **Description**: Test create command execution.
- **Line**: 130
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:130](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_custom_system_prompt`

- **Type**: function
- **Description**: Test custom system prompt can be set.
- **Line**: 94
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:94](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_delete_operation`

- **Type**: function
- **Description**: Test delete command execution (memory only).
- **Line**: 228
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:228](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_insert_operation`

- **Type**: function
- **Description**: Test insert command execution.
- **Line**: 200
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:200](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_memories_prefix`

- **Type**: function
- **Description**: Test /memories prefix validation for memory tools.
- **Line**: 53
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:53](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_memories_prefix_enforcement`

- **Type**: function
- **Description**: Test that /memories prefix is enforced for memory middleware.
- **Line**: 159
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:159](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_middleware_initialization`

- **Type**: function
- **Description**: Test middleware initializes correctly.
- **Line**: 85
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:85](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_path_prefix_enforcement`

- **Type**: function
- **Description**: Test that path prefixes are enforced.
- **Line**: 145
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:145](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_path_traversal_blocked`

- **Type**: function
- **Description**: Test that path traversal attempts are blocked.
- **Line**: 25
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:25](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_rename_operation`

- **Type**: function
- **Description**: Test rename command execution (memory only).
- **Line**: 252
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:252](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_str_replace_operation`

- **Type**: function
- **Description**: Test str_replace command execution.
- **Line**: 171
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:171](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

#### `test_view_operation`

- **Type**: function
- **Description**: Test view command execution.
- **Line**: 104
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py:104](../libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_anthropic.middleware.anthropic_tools.AnthropicToolsState`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.anthropic_tools.AnthropicToolsState

#### `langchain_anthropic.middleware.anthropic_tools.StateClaudeMemoryMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.anthropic_tools.StateClaudeMemoryMiddleware

#### `langchain_anthropic.middleware.anthropic_tools.StateClaudeTextEditorMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.anthropic_tools.StateClaudeTextEditorMiddleware

#### `langchain_anthropic.middleware.anthropic_tools._validate_path`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.anthropic_tools._validate_path

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.types.Command`

- **Type**: import
- **Description**: Imported module or function: langgraph.types.Command

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `AnthropicToolsState`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Deleted`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Goodbye`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `StateClaudeMemoryMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `StateClaudeTextEditorMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `With`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `_handle_create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `_handle_delete`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `_handle_insert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `_handle_rename`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `_handle_str_replace`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `_handle_view`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `_validate_path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `allowed_path_prefixes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `allowed_prefixes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `anthropic_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `attempts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `blocked`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `command`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `created_at`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `custom_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `delete`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `deleted`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `editor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `enforced`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `execution`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `fail`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_anthropic_tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
