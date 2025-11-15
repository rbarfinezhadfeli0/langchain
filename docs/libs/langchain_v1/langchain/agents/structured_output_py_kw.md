# Keywords: libs/langchain_v1/langchain/agents/structured_output.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/structured_output.py`.

---

### Classs

#### `AutoStrategy`

- **Type**: class
- **Description**: Automatically select the best strategy for structured output.
- **Line**: 418
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:418](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `__init__`

#### `MultipleStructuredOutputsError`

- **Type**: class
- **Description**: Raised when model returns multiple structured output tool calls when only one is expected.
- **Line**: 40
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:40](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `__init__`

#### `OutputToolBinding`

- **Type**: class
- **Description**: Information for tracking structured output tool metadata.

This contains all necessary information to handle structured responses
generated via tool calls, including the original schema, its type clas
- **Line**: 278
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:278](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `from_schema_spec`, `parse`

#### `ProviderStrategy`

- **Type**: class
- **Description**: Use the model provider's native structured output method.
- **Line**: 246
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:246](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `__init__`, `to_model_kwargs`

#### `ProviderStrategyBinding`

- **Type**: class
- **Description**: Information for tracking native structured output metadata.

This contains all necessary information to handle structured responses
generated via native provider output, including the original schema,
- **Line**: 332
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:332](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `from_schema_spec`, `parse`, `_extract_text_content_from_message`

#### `StructuredOutputError`

- **Type**: class
- **Description**: Base class for structured output errors.
- **Line**: 34
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:34](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: 

#### `StructuredOutputValidationError`

- **Type**: class
- **Description**: Raised when structured output tool call arguments fail to parse according to the schema.
- **Line**: 59
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:59](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `__init__`

#### `ToolStrategy`

- **Type**: class
- **Description**: Use a tool calling strategy for model responses.
- **Line**: 181
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:181](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `__init__`

#### `_SchemaSpec`

- **Type**: class
- **Description**: Describes a structured output schema.
- **Line**: 105
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:105](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Methods**: `__init__`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize AutoStrategy with schema.
- **Line**: 424
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:424](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Arguments**: `self`, `schema`

#### `_extract_text_content_from_message`

- **Type**: function
- **Description**: Extract text content from an AIMessage.

Args:
    message: The AI message to extract text from

Returns:
    The extracted text content
- **Line**: 392
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:392](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Arguments**: `self`, `message`

#### `_iter_variants`

- **Type**: function
- **Description**: Yield leaf variants from Union and JSON Schema oneOf.
- **Line**: 228
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:228](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Arguments**: `schema`

#### `_parse_with_schema`

- **Type**: function
- **Description**: Parse data using for any supported schema type.

Args:
    schema: The schema type (Pydantic model, `dataclass`, or `TypedDict`)
    schema_kind: One of `"pydantic"`, `"dataclass"`, `"typeddict"`, or

- **Line**: 76
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:76](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Arguments**: `schema`, `schema_kind`, `data`

#### `from_schema_spec`

- **Type**: function
- **Description**: Create a `ProviderStrategyBinding` instance from a `SchemaSpec`.

Args:
    schema_spec: The `SchemaSpec` to convert

Returns:
    A `ProviderStrategyBinding` instance for parsing native structured ou
- **Line**: 348
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:348](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Arguments**: `cls`, `schema_spec`

#### `parse`

- **Type**: function
- **Description**: Parse `AIMessage` content according to the schema.

Args:
    response: The `AIMessage` containing the structured output

Returns:
    The parsed response according to the schema

Raises:
    ValueErr
- **Line**: 362
- **Reference**: [libs/langchain_v1/langchain/agents/structured_output.py:362](../libs/langchain_v1/langchain/agents/structured_output_docs.md)
- **Arguments**: `self`, `response`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `dataclasses.dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.dataclass

#### `dataclasses.is_dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.is_dataclass

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_core.tools.StructuredTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.StructuredTool

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Catch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Classification`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Describes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Information`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Native`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Raised`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `ResponseFormat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `SchemaKind`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `SchemaSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `SchemaT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `StructuredTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `Supported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `TypeAdapter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py

#### `TypedDicts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/structured_output.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
