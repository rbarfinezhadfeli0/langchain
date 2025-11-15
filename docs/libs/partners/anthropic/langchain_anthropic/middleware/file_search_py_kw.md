# Keywords: libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/langchain_anthropic/middleware/file_search.py`.

---

### Classs

#### `StateFileSearchMiddleware`

- **Type**: class
- **Description**: Provides Glob and Grep search over state-based files.

This middleware adds two tools that search through virtual files in state:
- Glob: Fast file pattern matching by file path
- Grep: Fast content s
- **Line**: 87
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:87](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Methods**: `__init__`, `_handle_glob_search`, `_handle_grep_search`, `_format_grep_results`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the search middleware.

Args:
    state_key: State key to search (default: "text_editor_files").
        Use "memory_files" to search memory tool files.
- **Line**: 115
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:115](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `self`

#### `_expand`

- **Type**: function
- **Description**: Function: _expand
- **Line**: 30
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:30](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `current`

#### `_expand_include_patterns`

- **Type**: function
- **Description**: Expand brace patterns like ``*.{py,pyi}`` into a list of globs.
- **Line**: 23
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:23](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `pattern`

#### `_format_grep_results`

- **Type**: function
- **Description**: Format grep results based on output mode.
- **Line**: 307
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:307](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `self`, `results`, `output_mode`

#### `_handle_glob_search`

- **Type**: function
- **Description**: Handle glob search operation.

Args:
    pattern: The glob pattern to match files against.
    path: The directory to search in.
    state: The current agent state.

Returns:
    Newline-separated lis
- **Line**: 188
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:188](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `self`, `pattern`, `path`, `state`

#### `_handle_grep_search`

- **Type**: function
- **Description**: Handle grep search operation.

Args:
    pattern: The regular expression pattern to search for in file contents.
    path: The directory to search in.
    include: File pattern to filter (e.g., "*.js"
- **Line**: 247
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:247](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `self`, `pattern`, `path`, `include`, `output_mode`, `state`

#### `_is_valid_include_pattern`

- **Type**: function
- **Description**: Validate glob pattern used for include filters.
- **Line**: 57
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:57](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `pattern`

#### `_match_include_pattern`

- **Type**: function
- **Description**: Return True if the basename matches the include pattern.
- **Line**: 78
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:78](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `basename`, `pattern`

#### `glob_search`

- **Type**: function
- **Description**: Fast file pattern matching tool that works with any codebase size.

Supports glob patterns like **/*.js or src/**/*.ts.
Returns matching file paths sorted by modification time.
Use this tool when you 
- **Line**: 130
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:130](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `runtime`, `pattern`, `path`

#### `grep_search`

- **Type**: function
- **Description**: Fast content search tool that works with any codebase size.

Searches file contents using regular expressions. Supports full regex
syntax and filters files by pattern with the include parameter.

Args
- **Line**: 153
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/file_search.py:153](../libs/partners/anthropic/langchain_anthropic/middleware/file_search_docs.md)
- **Arguments**: `runtime`, `pattern`, `path`, `include`, `output_mode`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `fnmatch`

- **Type**: import
- **Description**: Imported module or function: fnmatch

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.tools.ToolRuntime`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.ToolRuntime

#### `langchain.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.tool

#### `langchain_anthropic.middleware.anthropic_tools.AnthropicToolsState`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.anthropic_tools.AnthropicToolsState

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pathlib.PurePosixPath`

- **Type**: import
- **Description**: Imported module or function: pathlib.PurePosixPath

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `AnthropicToolsState`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Compile`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Count`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `D417`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Expand`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Fast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `File`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Glob`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Grep`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Just`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Match`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Matching`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Newline`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Normalize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Provides`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `PurePosixPath`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Searches`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Sort`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `State`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `StateTextEditorToolMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Supports`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `ToolRuntime`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/file_search.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
