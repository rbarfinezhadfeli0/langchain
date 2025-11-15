# Keywords: libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py`.

---

### Classs

#### `AnthropicToolsState`

- **Type**: class
- **Description**: State schema for Anthropic text editor and memory tools.
- **Line**: 86
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:86](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: 

#### `FileData`

- **Type**: class
- **Description**: Data structure for storing file contents.
- **Line**: 47
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:47](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: 

#### `FilesystemClaudeMemoryMiddleware`

- **Type**: class
- **Description**: Filesystem-based memory tool middleware.

Provides Anthropic's memory tool using local filesystem for storage.
User handles persistence via volumes, git, or other mechanisms.
Enforces /memories prefix
- **Line**: 1079
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:1079](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: `__init__`

#### `FilesystemClaudeTextEditorMiddleware`

- **Type**: class
- **Description**: Filesystem-based text editor tool middleware.

Provides Anthropic's text_editor tool using local filesystem for storage.
User handles persistence via volumes, git, or other mechanisms.

Example:
    `
- **Line**: 1036
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:1036](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: `__init__`

#### `StateClaudeMemoryMiddleware`

- **Type**: class
- **Description**: State-based memory tool middleware.

Provides Anthropic's memory tool using LangGraph state for storage.
Files persist for the conversation thread. Enforces /memories prefix
and injects Anthropic's re
- **Line**: 598
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:598](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: `__init__`

#### `StateClaudeTextEditorMiddleware`

- **Type**: class
- **Description**: State-based text editor tool middleware.

Provides Anthropic's text_editor tool using LangGraph state for storage.
Files persist for the conversation thread.

Example:
    ```python
    from langchain
- **Line**: 560
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:560](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: `__init__`

#### `_FilesystemClaudeFileToolMiddleware`

- **Type**: class
- **Description**: Base class for filesystem-based file tool middleware (internal).
- **Line**: 641
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:641](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: `__init__`, `wrap_model_call`, `_validate_and_resolve_path`, `_handle_view`, `_handle_create`, `_handle_str_replace`, `_handle_insert`, `_handle_delete`, `_handle_rename`

#### `_StateClaudeFileToolMiddleware`

- **Type**: class
- **Description**: Base class for state-based file tool middleware (internal).
- **Line**: 159
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:159](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Methods**: `__init__`, `wrap_model_call`, `_handle_view`, `_handle_create`, `_handle_str_replace`, `_handle_insert`, `_handle_delete`, `_handle_rename`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the memory middleware.

Args:
    root_path: Root directory for file operations.
    allowed_prefixes: Optional list of allowed virtual path prefixes.
        Defaults to ["/memories"].
   
- **Line**: 1099
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:1099](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`

#### `_handle_create`

- **Type**: function
- **Description**: Handle create command.
- **Line**: 875
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:875](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`, `args`, `tool_call_id`

#### `_handle_delete`

- **Type**: function
- **Description**: Handle delete command.
- **Line**: 982
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:982](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`, `args`, `tool_call_id`

#### `_handle_insert`

- **Type**: function
- **Description**: Handle insert command.
- **Line**: 937
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:937](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`, `args`, `tool_call_id`

#### `_handle_rename`

- **Type**: function
- **Description**: Handle rename command.
- **Line**: 1005
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:1005](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`, `args`, `tool_call_id`

#### `_handle_str_replace`

- **Type**: function
- **Description**: Handle str_replace command.
- **Line**: 900
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:900](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`, `args`, `tool_call_id`

#### `_handle_view`

- **Type**: function
- **Description**: Handle view command.
- **Line**: 833
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:833](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`, `args`, `tool_call_id`

#### `_list_directory`

- **Type**: function
- **Description**: List files in a directory.

Args:
    files: Files dict.
    path: Normalized directory path.

Returns:
    Sorted list of file paths in the directory.
- **Line**: 134
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:134](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `files`, `path`

#### `_validate_and_resolve_path`

- **Type**: function
- **Description**: Validate and resolve a virtual path to filesystem path.

Args:
    path: Virtual path (e.g., /file.txt or /src/main.py).

Returns:
    Resolved absolute filesystem path within root_path.

Raises:
    
- **Line**: 786
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:786](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `self`, `path`

#### `_validate_path`

- **Type**: function
- **Description**: Validate and normalize file path for security.

Args:
    path: The path to validate.
    allowed_prefixes: Optional list of allowed path prefixes.

Returns:
    Normalized canonical path.

Raises:
  
- **Line**: 96
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py:96](../libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools_docs.md)
- **Arguments**: `path`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `datetime.timezone`

- **Type**: import
- **Description**: Imported module or function: datetime.timezone

### Identifiers

#### `ALWAYS`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `ANYTHING`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `ASSUME`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `BEFORE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `DIRECTORY`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `DOING`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `ELSE`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Enforces`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Existing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `File`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `FileNotFoundError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Files`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Filesystem`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `FilesystemMemoryToolMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `FilesystemTextEditorToolMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `IMPORTANT`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `INTERRUPTION`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Inject`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Insert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Line`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `Lines`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/anthropic_tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
