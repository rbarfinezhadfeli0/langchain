# Keywords: libs/core/langchain_core/output_parsers/string.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/string.py`.

---

### Classs

#### `StrOutputParser`

- **Type**: class
- **Description**: OutputParser that parses `LLMResult` into the top likely string.
- **Line**: 8
- **Reference**: [libs/core/langchain_core/output_parsers/string.py:8](../libs/core/langchain_core/output_parsers/string_docs.md)
- **Methods**: `is_lc_serializable`, `get_lc_namespace`, `_type`, `parse`

### Functions

#### `_type`

- **Type**: function
- **Description**: Return the output parser type for serialization.
- **Line**: 30
- **Reference**: [libs/core/langchain_core/output_parsers/string.py:30](../libs/core/langchain_core/output_parsers/string_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "output_parser"]`
- **Line**: 21
- **Reference**: [libs/core/langchain_core/output_parsers/string.py:21](../libs/core/langchain_core/output_parsers/string_docs.md)
- **Arguments**: `cls`

#### `is_lc_serializable`

- **Type**: function
- **Description**: `StrOutputParser` is serializable.

Returns:
    `True`
- **Line**: 12
- **Reference**: [libs/core/langchain_core/output_parsers/string.py:12](../libs/core/langchain_core/output_parsers/string_docs.md)
- **Arguments**: `cls`

#### `parse`

- **Type**: function
- **Description**: Returns the input text with no changes.
- **Line**: 35
- **Reference**: [libs/core/langchain_core/output_parsers/string.py:35](../libs/core/langchain_core/output_parsers/string_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_core.output_parsers.transform.BaseTransformOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.transform.BaseTransformOutputParser

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `BaseTransformOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `OutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `changes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `likely`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `namespace`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `object`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `output_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `output_parsers`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `parser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `parses`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `serialization`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `string`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `text`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `that`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `transform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `typing_extensions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py

#### `with`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/string.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
