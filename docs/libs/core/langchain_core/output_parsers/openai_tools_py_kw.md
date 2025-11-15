# Keywords: libs/core/langchain_core/output_parsers/openai_tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/openai_tools.py`.

---

### Classs

#### `JsonOutputKeyToolsParser`

- **Type**: class
- **Description**: Parse tools from OpenAI response.
- **Line**: 218
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:218](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Methods**: `parse_result`

#### `JsonOutputToolsParser`

- **Type**: class
- **Description**: Parse tools from OpenAI response.
- **Line**: 138
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:138](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Methods**: `parse_result`, `parse`

#### `PydanticToolsParser`

- **Type**: class
- **Description**: Parse tools from OpenAI response.
- **Line**: 299
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:299](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Methods**: `parse_result`

### Functions

#### `make_invalid_tool_call`

- **Type**: function
- **Description**: Create an InvalidToolCall from a raw tool call.

Args:
    raw_tool_call: The raw tool call.
    error_msg: The error message.

Returns:
    An InvalidToolCall instance with the error message.
- **Line**: 79
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:79](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Arguments**: `raw_tool_call`, `error_msg`

#### `parse`

- **Type**: function
- **Description**: Parse the output of an LLM call to a list of tool calls.

Args:
    text: The output of the LLM call.

Returns:
    The parsed tool calls.
- **Line**: 206
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:206](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Arguments**: `self`, `text`

#### `parse_result`

- **Type**: function
- **Description**: Parse the result of an LLM call to a list of Pydantic objects.

Args:
    result: The result of the LLM call.
    partial: Whether to parse partial JSON.
        If `True`, the output will be a JSON o
- **Line**: 307
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:307](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Arguments**: `self`, `result`

#### `parse_tool_call`

- **Type**: function
- **Description**: Parse a single tool call.

Args:
    raw_tool_call: The raw tool call to parse.
    partial: Whether to parse partial JSON.
    strict: Whether to allow non-JSON-compliant strings.
    return_id: Whet
- **Line**: 27
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:27](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Arguments**: `raw_tool_call`

#### `parse_tool_calls`

- **Type**: function
- **Description**: Parse a list of tool calls.

Args:
    raw_tool_calls: The raw tool calls to parse.
    partial: Whether to parse partial JSON.
    strict: Whether to allow non-JSON-compliant strings.
    return_id: 
- **Line**: 100
- **Reference**: [libs/core/langchain_core/output_parsers/openai_tools.py:100](../libs/core/langchain_core/output_parsers/openai_tools_docs.md)
- **Arguments**: `raw_tool_calls`

### Imports

#### `copy`

- **Type**: import
- **Description**: Imported module or function: copy

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `json.JSONDecodeError`

- **Type**: import
- **Description**: Imported module or function: json.JSONDecodeError

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.InvalidToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.InvalidToolCall

#### `langchain_core.messages.tool.invalid_tool_call`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.tool.invalid_tool_call

#### `langchain_core.messages.tool.tool_call`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.tool.tool_call

#### `langchain_core.output_parsers.transform.BaseCumulativeTransformOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.transform.BaseCumulativeTransformOutputParser

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.utils.json.parse_partial_json`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_partial_json

#### `langchain_core.utils.pydantic.TypeBaseModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.TypeBaseModel

#### `langchain_core.utils.pydantic.is_pydantic_v1_subclass`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.is_pydantic_v1_subclass

#### `langchain_core.utils.pydantic.is_pydantic_v2_subclass`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.is_pydantic_v2_subclass

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pydantic.SkipValidation`

- **Type**: import
- **Description**: Imported module or function: pydantic.SkipValidation

#### `pydantic.ValidationError`

- **Type**: import
- **Description**: Imported module or function: pydantic.ValidationError

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `BaseCumulativeTransformOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Common`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `InvalidToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `SkipValidation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Support`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `TypeBaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `ValidationError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `backward`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `cached`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/openai_tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
