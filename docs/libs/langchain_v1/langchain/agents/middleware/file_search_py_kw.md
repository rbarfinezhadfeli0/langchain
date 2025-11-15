# Keywords: libs/langchain_v1/langchain/agents/middleware/file_search.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/file_search.py`.

---

### Classs

#### `FilesystemFileSearchMiddleware`

- **Type**: class
- **Description**: Provides Glob and Grep search over filesystem files.

This middleware adds two tools that search through local filesystem:

- Glob: Fast file pattern matching by file path
- Grep: Fast content search 
- **Line**: 87
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:87](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Methods**: `__init__`, `_validate_and_resolve_path`, `_ripgrep_search`, `_python_search`, `_format_grep_results`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the search middleware.

Args:
    root_path: Root directory to search.
    use_ripgrep: Whether to use ripgrep for search.

        Falls back to Python if ripgrep unavailable.
    max_file
- **Line**: 112
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:112](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `self`

#### `_expand`

- **Type**: function
- **Description**: Function: _expand
- **Line**: 30
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:30](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `current`

#### `_expand_include_patterns`

- **Type**: function
- **Description**: Expand brace patterns like `*.{py,pyi}` into a list of globs.
- **Line**: 23
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:23](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `pattern`

#### `_format_grep_results`

- **Type**: function
- **Description**: Format grep results based on output mode.
- **Line**: 355
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:355](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `self`, `results`, `output_mode`

#### `_is_valid_include_pattern`

- **Type**: function
- **Description**: Validate glob pattern used for include filters.
- **Line**: 57
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:57](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `pattern`

#### `_match_include_pattern`

- **Type**: function
- **Description**: Return True if the basename matches the include pattern.
- **Line**: 78
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:78](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `basename`, `pattern`

#### `_python_search`

- **Type**: function
- **Description**: Search using Python regex (fallback).
- **Line**: 312
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:312](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `self`, `pattern`, `base_path`, `include`

#### `_ripgrep_search`

- **Type**: function
- **Description**: Search using ripgrep subprocess.
- **Line**: 259
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:259](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `self`, `pattern`, `base_path`, `include`

#### `_validate_and_resolve_path`

- **Type**: function
- **Description**: Validate and resolve a virtual path to filesystem path.
- **Line**: 235
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:235](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `self`, `path`

#### `glob_search`

- **Type**: function
- **Description**: Fast file pattern matching tool that works with any codebase size.

Supports glob patterns like `**/*.js` or `src/**/*.ts`.

Returns matching file paths sorted by modification time.

Use this tool whe
- **Line**: 134
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:134](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `pattern`, `path`

#### `grep_search`

- **Type**: function
- **Description**: Fast content search tool that works with any codebase size.

Searches file contents using regular expressions. Supports full regex
syntax and filters files by pattern with the include parameter.

Args
- **Line**: 177
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/file_search.py:177](../libs/langchain_v1/langchain/agents/middleware/file_search_docs.md)
- **Arguments**: `pattern`, `path`, `include`, `output_mode`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `contextlib.suppress`

- **Type**: import
- **Description**: Imported module or function: contextlib.suppress

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `datetime.timezone`

- **Type**: import
- **Description**: Imported module or function: datetime.timezone

#### `fnmatch`

- **Type**: import
- **Description**: Imported module or function: fnmatch

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `CalledProcessError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Compile`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Count`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Expand`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Fallback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Falls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Fast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `File`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `FileNotFoundError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Glob`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Grep`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Just`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Matching`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Newline`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Normalize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `PermissionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Provides`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Root`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `S603`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Searches`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Skip`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py

#### `Supports`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/file_search.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
