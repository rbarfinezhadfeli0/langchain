# Keywords: libs/core/langchain_core/utils/json.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/utils/json.py`.

---

### Functions

#### `_custom_parser`

- **Type**: function
- **Description**: Custom parser for multiline strings.

The LLM response for `action_input` may be a multiline
string containing unescaped newlines, tabs or quotes. This function
replaces those characters with their es
- **Line**: 25
- **Reference**: [libs/core/langchain_core/utils/json.py:25](../libs/core/langchain_core/utils/json_docs.md)
- **Arguments**: `multiline_string`

#### `_parse_json`

- **Type**: function
- **Description**: Function: _parse_json
- **Line**: 162
- **Reference**: [libs/core/langchain_core/utils/json.py:162](../libs/core/langchain_core/utils/json_docs.md)
- **Arguments**: `json_str`

#### `_replace_new_line`

- **Type**: function
- **Description**: Function: _replace_new_line
- **Line**: 15
- **Reference**: [libs/core/langchain_core/utils/json.py:15](../libs/core/langchain_core/utils/json_docs.md)
- **Arguments**: `match`

#### `parse_and_check_json_markdown`

- **Type**: function
- **Description**: Parse and check a JSON string from a Markdown string.

Checks that it contains the expected keys.

Args:
    text: The Markdown string.
    expected_keys: The expected keys in the JSON string.

Return
- **Line**: 175
- **Reference**: [libs/core/langchain_core/utils/json.py:175](../libs/core/langchain_core/utils/json_docs.md)
- **Arguments**: `text`, `expected_keys`

#### `parse_json_markdown`

- **Type**: function
- **Description**: Parse a JSON string from a Markdown string.

Args:
    json_string: The Markdown string.
    parser: The parser to use. Defaults to `parse_partial_json`.

Returns:
    The parsed JSON object as a Pyth
- **Line**: 135
- **Reference**: [libs/core/langchain_core/utils/json.py:135](../libs/core/langchain_core/utils/json_docs.md)
- **Arguments**: `json_string`

#### `parse_partial_json`

- **Type**: function
- **Description**: Parse a JSON string that may be missing closing braces.

Args:
    s: The JSON string to parse.
    strict: Whether to use strict parsing.

Returns:
    The parsed JSON object as a Python dictionary.
- **Line**: 51
- **Reference**: [libs/core/langchain_core/utils/json.py:51](../libs/core/langchain_core/utils/json_docs.md)
- **Arguments**: `s`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Adapted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Checks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Close`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `KillianLucas`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `License`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Match`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Mismatched`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Replace`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Reverse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Strip`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Utilities`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `_json_markdown_re`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `_json_strip_chars`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `action_input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `assume`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `backtick`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `backticks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `blob`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py

#### `braces`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/json.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
