# Keywords: libs/core/langchain_core/output_parsers/json.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/json.py`.

---

### Classs

#### `JsonOutputParser`

- **Type**: class
- **Description**: Parse the output of an LLM call to a JSON object.

Probably the most reliable output parser for getting structured data that does *not*
use function calling.

When used in streaming mode, it will yiel
- **Line**: 31
- **Reference**: [libs/core/langchain_core/output_parsers/json.py:31](../libs/core/langchain_core/output_parsers/json_docs.md)
- **Methods**: `_diff`, `_get_schema`, `parse_result`, `parse`, `get_format_instructions`, `_type`

### Functions

#### `_diff`

- **Type**: function
- **Description**: Function: _diff
- **Line**: 49
- **Reference**: [libs/core/langchain_core/output_parsers/json.py:49](../libs/core/langchain_core/output_parsers/json_docs.md)
- **Arguments**: `self`, `prev`, `next`

#### `_get_schema`

- **Type**: function
- **Description**: Function: _get_schema
- **Line**: 53
- **Reference**: [libs/core/langchain_core/output_parsers/json.py:53](../libs/core/langchain_core/output_parsers/json_docs.md)
- **Arguments**: `pydantic_object`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 122
- **Reference**: [libs/core/langchain_core/output_parsers/json.py:122](../libs/core/langchain_core/output_parsers/json_docs.md)
- **Arguments**: `self`

#### `get_format_instructions`

- **Type**: function
- **Description**: Return the format instructions for the JSON output.

Returns:
    The format instructions for the JSON output.
- **Line**: 100
- **Reference**: [libs/core/langchain_core/output_parsers/json.py:100](../libs/core/langchain_core/output_parsers/json_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Parse the output of an LLM call to a JSON object.

Args:
    text: The output of the LLM call.

Returns:
    The parsed JSON object.
- **Line**: 89
- **Reference**: [libs/core/langchain_core/output_parsers/json.py:89](../libs/core/langchain_core/output_parsers/json_docs.md)
- **Arguments**: `self`, `text`

#### `parse_result`

- **Type**: function
- **Description**: Parse the result of an LLM call to a JSON object.

Args:
    result: The result of the LLM call.
    partial: Whether to parse partial JSON objects.
        If `True`, the output will be a JSON object
- **Line**: 59
- **Reference**: [libs/core/langchain_core/output_parsers/json.py:59](../libs/core/langchain_core/output_parsers/json_docs.md)
- **Arguments**: `self`, `result`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `json.JSONDecodeError`

- **Type**: import
- **Description**: Imported module or function: json.JSONDecodeError

#### `jsonpatch`

- **Type**: import
- **Description**: Imported module or function: jsonpatch

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.output_parsers.format_instructions.JSON_FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.format_instructions.JSON_FORMAT_INSTRUCTIONS

#### `langchain_core.output_parsers.transform.BaseCumulativeTransformOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.transform.BaseCumulativeTransformOutputParser

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.utils.json.parse_and_check_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_and_check_json_markdown

#### `langchain_core.utils.json.parse_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_json_markdown

#### `langchain_core.utils.json.parse_partial_json`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_partial_json

#### `pydantic`

- **Type**: import
- **Description**: Imported module or function: pydantic

#### `pydantic.SkipValidation`

- **Type**: import
- **Description**: Imported module or function: pydantic.SkipValidation

#### `pydantic.v1.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.v1.BaseModel

#### `typing.Annotated`

- **Type**: import
- **Description**: Imported module or function: typing.Annotated

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `BaseCumulativeTransformOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Copy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `JSONPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Parser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Probably`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `PydanticBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `SimpleJsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `SkipValidation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `TBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `altering`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `bound`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `compatibility`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/json.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
