# Keywords: libs/core/langchain_core/output_parsers/pydantic.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/pydantic.py`.

---

### Classs

#### `PydanticOutputParser`

- **Type**: class
- **Description**: Parse an output using a Pydantic model.
- **Line**: 19
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:19](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Methods**: `_parse_obj`, `_parser_exception`, `parse_result`, `parse`, `get_format_instructions`, `_type`, `OutputType`

### Functions

#### `OutputType`

- **Type**: function
- **Description**: Return the Pydantic model.
- **Line**: 108
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:108](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Arguments**: `self`

#### `_parse_obj`

- **Type**: function
- **Description**: Function: _parse_obj
- **Line**: 25
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:25](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Arguments**: `self`, `obj`

#### `_parser_exception`

- **Type**: function
- **Description**: Function: _parser_exception
- **Line**: 37
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:37](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Arguments**: `self`, `e`, `json_object`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 103
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:103](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Arguments**: `self`

#### `get_format_instructions`

- **Type**: function
- **Description**: Return the format instructions for the JSON output.

Returns:
    The format instructions for the JSON output.
- **Line**: 82
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:82](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Parse the output of an LLM call to a Pydantic object.

Args:
    text: The output of the LLM call.

Returns:
    The parsed Pydantic object.
- **Line**: 71
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:71](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Arguments**: `self`, `text`

#### `parse_result`

- **Type**: function
- **Description**: Parse the result of an LLM call to a Pydantic object.

Args:
    result: The result of the LLM call.
    partial: Whether to parse partial JSON objects.
        If `True`, the output will be a JSON ob
- **Line**: 45
- **Reference**: [libs/core/langchain_core/output_parsers/pydantic.py:45](../libs/core/langchain_core/output_parsers/pydantic_docs.md)
- **Arguments**: `self`, `result`

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.output_parsers.JsonOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.JsonOutputParser

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.utils.pydantic.PydanticBaseModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.PydanticBaseModel

#### `langchain_core.utils.pydantic.TBaseModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.TBaseModel

#### `pydantic`

- **Type**: import
- **Description**: Imported module or function: pydantic

#### `pydantic.SkipValidation`

- **Type**: import
- **Description**: Imported module or function: pydantic.SkipValidation

#### `typing.Annotated`

- **Type**: import
- **Description**: Imported module or function: typing.Annotated

#### `typing.Generic`

- **Type**: import
- **Description**: Imported module or function: typing.Generic

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Copy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `JsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `PydanticBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `SkipValidation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `TBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `ValidationError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `_get_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `altering`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `compatibility`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `completion`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `conform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `conforms`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/pydantic.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
