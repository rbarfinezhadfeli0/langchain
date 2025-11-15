# Keywords: libs/core/langchain_core/output_parsers/openai_functions.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/openai_functions.py`.

---

### Classs

#### `JsonKeyOutputFunctionsParser`

- **Type**: class
- **Description**: Parse an output as the element of the JSON object.
- **Line**: 157
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:157](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Methods**: `parse_result`

#### `JsonOutputFunctionsParser`

- **Type**: class
- **Description**: Parse an output as the JSON object.
- **Line**: 58
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:58](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Methods**: `_type`, `_diff`, `parse_result`, `parse`

#### `OutputFunctionsParser`

- **Type**: class
- **Description**: Parse an output that is one of sets of values.
- **Line**: 22
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:22](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Methods**: `parse_result`

#### `PydanticAttrOutputFunctionsParser`

- **Type**: class
- **Description**: Parse an output as an attribute of a Pydantic object.
- **Line**: 295
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:295](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Methods**: `parse_result`

#### `PydanticOutputFunctionsParser`

- **Type**: class
- **Description**: Parse an output as a Pydantic object.

This parser is used to parse the output of a chat model that uses OpenAI function
format to invoke functions.

The parser extracts the function call invocation a
- **Line**: 179
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:179](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Methods**: `validate_schema`, `parse_result`

### Functions

#### `_diff`

- **Type**: function
- **Description**: Function: _diff
- **Line**: 77
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:77](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Arguments**: `self`, `prev`, `next`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 73
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:73](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Parse the output of an LLM call to a JSON object.

Args:
    text: The output of the LLM call.

Returns:
    The parsed JSON object.
- **Line**: 145
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:145](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Arguments**: `self`, `text`

#### `parse_result`

- **Type**: function
- **Description**: Parse the result of an LLM call to a JSON object.

Args:
    result: The result of the LLM call.
    partial: Whether to parse partial JSON objects.

Returns:
    The parsed JSON object.
- **Line**: 302
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:302](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Arguments**: `self`, `result`

#### `validate_schema`

- **Type**: function
- **Description**: Validate the Pydantic schema.

Args:
    values: The values to validate.

Returns:
    The validated values.

Raises:
    ValueError: If the schema is not a Pydantic schema.
- **Line**: 231
- **Reference**: [libs/core/langchain_core/output_parsers/openai_functions.py:231](../libs/core/langchain_core/output_parsers/openai_functions_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `copy`

- **Type**: import
- **Description**: Imported module or function: copy

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `jsonpatch`

- **Type**: import
- **Description**: Imported module or function: jsonpatch

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.output_parsers.BaseCumulativeTransformOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseCumulativeTransformOutputParser

#### `langchain_core.output_parsers.BaseGenerationOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseGenerationOutputParser

#### `langchain_core.output_parsers.json.parse_partial_json`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.json.parse_partial_json

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `pydantic.v1.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.v1.BaseModel

#### `types.GenericAlias`

- **Type**: import
- **Description**: Imported module or function: types.GenericAlias

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `BaseCumulativeTransformOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `BaseGenerationOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `BaseModelV1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Cookie`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `GenericAlias`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `OutputParserExcept`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Parsers`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `args_only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `attr`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `attr_name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_functions.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
