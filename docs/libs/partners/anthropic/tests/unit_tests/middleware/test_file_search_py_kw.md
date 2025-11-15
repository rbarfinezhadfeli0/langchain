# Keywords: libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py`.

---

### Classs

#### `TestFilesystemGrepSearch`

- **Type**: class
- **Description**: Tests for filesystem-backed grep search.
- **Line**: 240
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:240](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Methods**: `test_grep_content_mode`, `test_grep_count_mode`, `test_grep_with_include_filter`, `test_grep_with_brace_expansion_filter`, `test_grep_with_base_path`, `test_grep_no_matches`, `test_grep_invalid_regex`

#### `TestGlobSearch`

- **Type**: class
- **Description**: Test Glob file pattern matching.
- **Line**: 24
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:24](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Methods**: `test_glob_basic_pattern`, `test_glob_recursive_pattern`, `test_glob_with_base_path`, `test_glob_no_matches`, `test_glob_sorts_by_modified_time`

#### `TestGrepSearch`

- **Type**: class
- **Description**: Test Grep content search.
- **Line**: 172
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:172](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Methods**: `test_grep_files_with_matches_mode`, `test_grep_invalid_include_pattern`

#### `TestSearchMiddlewareInitialization`

- **Type**: class
- **Description**: Test search middleware initialization.
- **Line**: 9
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:9](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Methods**: `test_middleware_initialization`, `test_custom_state_key`

#### `TestSearchWithDifferentBackends`

- **Type**: class
- **Description**: Test searching with different backend configurations.
- **Line**: 450
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:450](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Methods**: `test_glob_default_backend`, `test_grep_default_backend`, `test_search_with_single_store`

### Functions

#### `test_custom_state_key`

- **Type**: function
- **Description**: Test middleware with custom state key.
- **Line**: 18
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:18](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_glob_basic_pattern`

- **Type**: function
- **Description**: Test basic glob pattern matching.
- **Line**: 27
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:27](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_glob_default_backend`

- **Type**: function
- **Description**: Test that glob searches the default backend (text_editor_files).
- **Line**: 453
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:453](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_glob_no_matches`

- **Type**: function
- **Description**: Test glob with no matching files.
- **Line**: 124
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:124](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_glob_recursive_pattern`

- **Type**: function
- **Description**: Test recursive glob pattern matching.
- **Line**: 62
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:62](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_glob_sorts_by_modified_time`

- **Type**: function
- **Description**: Test that glob results are sorted by modification time.
- **Line**: 144
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:144](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_glob_with_base_path`

- **Type**: function
- **Description**: Test glob with base path restriction.
- **Line**: 96
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:96](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_content_mode`

- **Type**: function
- **Description**: Test grep with content output mode.
- **Line**: 243
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:243](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_count_mode`

- **Type**: function
- **Description**: Test grep with count output mode.
- **Line**: 272
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:272](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_default_backend`

- **Type**: function
- **Description**: Test that grep searches the default backend (text_editor_files).
- **Line**: 482
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:482](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_files_with_matches_mode`

- **Type**: function
- **Description**: Test grep with files_with_matches output mode.
- **Line**: 175
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:175](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_invalid_include_pattern`

- **Type**: function
- **Description**: Return error when include glob is invalid.
- **Line**: 214
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:214](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_invalid_regex`

- **Type**: function
- **Description**: Test grep with invalid regex pattern.
- **Line**: 429
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:429](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_no_matches`

- **Type**: function
- **Description**: Test grep with no matching content.
- **Line**: 403
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:403](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_with_base_path`

- **Type**: function
- **Description**: Test grep with base path restriction.
- **Line**: 371
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:371](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_with_brace_expansion_filter`

- **Type**: function
- **Description**: Test grep with brace expansion in include filter.
- **Line**: 333
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:333](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_grep_with_include_filter`

- **Type**: function
- **Description**: Test grep with include file pattern filter.
- **Line**: 301
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:301](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_middleware_initialization`

- **Type**: function
- **Description**: Test middleware initializes correctly.
- **Line**: 12
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:12](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

#### `test_search_with_single_store`

- **Type**: function
- **Description**: Test searching with a specific state key.
- **Line**: 517
- **Reference**: [libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py:517](../libs/partners/anthropic/tests/unit_tests/middleware/test_file_search_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_anthropic.middleware.anthropic_tools.AnthropicToolsState`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.anthropic_tools.AnthropicToolsState

#### `langchain_anthropic.middleware.file_search.StateFileSearchMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.middleware.file_search.StateFileSearchMiddleware

### Identifiers

#### `AnthropicToolsState`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Documentation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Glob`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Grep`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Most`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Project`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `README`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `StateFileSearchMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `_handle_glob_search`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `_handle_grep_search`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `anthropic_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `backed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `backend`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `brace`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `configurations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `const`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `created_at`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `directly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `expansion`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `file_search`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `files`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `files_with_matches`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `filesystem`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `find`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `first`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/middleware/test_file_search.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
