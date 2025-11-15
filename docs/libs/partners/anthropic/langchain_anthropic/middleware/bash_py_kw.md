# Keywords: libs/partners/anthropic/langchain_anthropic/middleware/bash.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/langchain_anthropic/middleware/bash.py`.

---

### Classs

#### `ClaudeBashToolMiddleware`

- **Type**: class
- **Description**: Middleware that exposes Anthropic's native bash tool to models.
- **Line**: 19
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/bash.py:19](../libs/partners/anthropic/langchain_anthropic/middleware/bash_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize middleware for Claude's native bash tool.

Args:
    workspace_root: Base directory for the shell session.
        If omitted, a temporary directory is created.
    startup_commands: Option
- **Line**: 22
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/bash.py:22](../libs/partners/anthropic/langchain_anthropic/middleware/bash_docs.md)
- **Arguments**: `self`, `workspace_root`

#### `wrap_model_call`

- **Type**: function
- **Description**: Replace parent's shell tool with Claude's bash descriptor.
- **Line**: 58
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/bash.py:58](../libs/partners/anthropic/langchain_anthropic/middleware/bash_docs.md)
- **Arguments**: `self`, `request`, `handler`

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

#### `langchain.agents.middleware.shell_tool.ShellToolMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.shell_tool.ShellToolMiddleware

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Claude`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Execution`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Parent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Replace`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `ShellToolMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `awrap_model_call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `bash`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `bash_20250124`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `commands`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `constants`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `controlling`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `created`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `creates`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `descriptor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `directory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `executed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `execution_policy`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `exposes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `filtered`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `getattr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/bash.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
