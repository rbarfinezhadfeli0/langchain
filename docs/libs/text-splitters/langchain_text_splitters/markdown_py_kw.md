# Keywords: libs/text-splitters/langchain_text_splitters/markdown.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/markdown.py`.

---

### Classs

#### `ExperimentalMarkdownSyntaxTextSplitter`

- **Type**: class
- **Description**: An experimental text splitter for handling Markdown syntax.

This splitter aims to retain the exact whitespace of the original text while
extracting structured metadata, such as headers. It is a re-im
- **Line**: 284
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:284](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Methods**: `__init__`, `split_text`, `_resolve_header_stack`, `_resolve_code_chunk`, `_complete_chunk_doc`, `_match_header`, `_match_code`, `_match_horz`

#### `HeaderType`

- **Type**: class
- **Description**: Header type as typed dict.
- **Line**: 276
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:276](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Methods**: 

#### `LineType`

- **Type**: class
- **Description**: Line type as typed dict.
- **Line**: 269
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:269](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Methods**: 

#### `MarkdownHeaderTextSplitter`

- **Type**: class
- **Description**: Splitting markdown files based on specified headers.
- **Line**: 23
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:23](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Methods**: `__init__`, `_is_custom_header`, `aggregate_lines_to_chunks`, `split_text`

#### `MarkdownTextSplitter`

- **Type**: class
- **Description**: Attempts to split the text along Markdown-formatted headings.
- **Line**: 14
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:14](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Methods**: `__init__`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the text splitter with header splitting and formatting options.

This constructor sets up the required configuration for splitting text into
chunks based on specified headers and formatting
- **Line**: 328
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:328](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `headers_to_split_on`, `return_each_line`, `strip_headers`

#### `_complete_chunk_doc`

- **Type**: function
- **Description**: Function: _complete_chunk_doc
- **Line**: 440
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:440](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`

#### `_is_custom_header`

- **Type**: function
- **Description**: Check if line matches a custom header pattern.

Args:
    line: The line to check
    sep: The separator pattern to match

Returns:
    True if the line matches the custom pattern format
- **Line**: 55
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:55](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `line`, `sep`

#### `_match_code`

- **Type**: function
- **Description**: Function: _match_code
- **Line**: 460
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:460](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `line`

#### `_match_header`

- **Type**: function
- **Description**: Function: _match_header
- **Line**: 453
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:453](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `line`

#### `_match_horz`

- **Type**: function
- **Description**: Function: _match_horz
- **Line**: 464
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:464](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `line`

#### `_resolve_code_chunk`

- **Type**: function
- **Description**: Function: _resolve_code_chunk
- **Line**: 431
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:431](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `current_line`, `raw_lines`

#### `_resolve_header_stack`

- **Type**: function
- **Description**: Function: _resolve_header_stack
- **Line**: 423
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:423](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `header_depth`, `header_text`

#### `aggregate_lines_to_chunks`

- **Type**: function
- **Description**: Combine lines with common metadata into chunks.

Args:
    lines: Line of text / associated header metadata
- **Line**: 86
- **Reference**: [libs/text-splitters/langchain_text_splitters/markdown.py:86](../libs/text-splitters/langchain_text_splitters/markdown_docs.md)
- **Arguments**: `self`, `lines`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Attempts`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Clear`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Code`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Discard`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Escape`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Exclude`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Extracts`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Features`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Header`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Headers`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Keep`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Line`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `MARKDOWN`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Match`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Push`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `RecursiveCharacterTextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Reset`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Retains`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Splits`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py

#### `Splitting`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/markdown.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
