# Keywords: libs/langchain/langchain_classic/output_parsers/structured.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/output_parsers/structured.py`.

---

### Classs

#### `ResponseSchema`

- **Type**: class
- **Description**: Schema for a response from a structured output parser.
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/output_parsers/structured.py:18](../libs/langchain/langchain_classic/output_parsers/structured_docs.md)
- **Methods**: 

#### `StructuredOutputParser`

- **Type**: class
- **Description**: Parse the output of an LLM call to a structured output.
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/output_parsers/structured.py:37](../libs/langchain/langchain_classic/output_parsers/structured_docs.md)
- **Methods**: `from_response_schemas`, `get_format_instructions`, `parse`, `_type`

### Functions

#### `_get_sub_string`

- **Type**: function
- **Description**: Function: _get_sub_string
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/output_parsers/structured.py:29](../libs/langchain/langchain_classic/output_parsers/structured_docs.md)
- **Arguments**: `schema`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 115
- **Reference**: [libs/langchain/langchain_classic/output_parsers/structured.py:115](../libs/langchain/langchain_classic/output_parsers/structured_docs.md)
- **Arguments**: `self`

#### `from_response_schemas`

- **Type**: function
- **Description**: Create a StructuredOutputParser from a list of ResponseSchema.

Args:
    response_schemas: The schemas for the response.

Returns:
    An instance of StructuredOutputParser.
- **Line**: 44
- **Reference**: [libs/langchain/langchain_classic/output_parsers/structured.py:44](../libs/langchain/langchain_classic/output_parsers/structured_docs.md)
- **Arguments**: `cls`, `response_schemas`

#### `get_format_instructions`

- **Type**: function
- **Description**: Get format instructions for the output parser.

Example:
```python
from langchain_classic.output_parsers.structured import (
    StructuredOutputParser, ResponseSchema
)

response_schemas = [
    Resp
- **Line**: 58
- **Reference**: [libs/langchain/langchain_classic/output_parsers/structured.py:58](../libs/langchain/langchain_classic/output_parsers/structured_docs.md)
- **Arguments**: `self`, `only_json`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 110
- **Reference**: [libs/langchain/langchain_classic/output_parsers/structured.py:110](../libs/langchain/langchain_classic/output_parsers/structured_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.output_parsers.format_instructions.STRUCTURED_FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.format_instructions.STRUCTURED_FORMAT_INSTRUCTIONS

#### `langchain_classic.output_parsers.format_instructions.STRUCTURED_FORMAT_SIMPLE_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.format_instructions.STRUCTURED_FORMAT_SIMPLE_INSTRUCTIONS

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.output_parsers.json.parse_and_check_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.json.parse_and_check_json_markdown

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `Markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `expected_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `following`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `format_instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `formatted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `including`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `instance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `introducing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `join`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `json`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `leading`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `line_template`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `noqa`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `only_json`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `output_parsers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py

#### `parse_and_check_json_markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/structured.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
