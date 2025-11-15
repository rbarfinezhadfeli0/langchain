# Keywords: libs/partners/anthropic/langchain_anthropic/output_parsers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/langchain_anthropic/output_parsers.py`.

---

### Classs

#### `ToolsOutputParser`

- **Type**: class
- **Description**: Output parser for tool calls.
- **Line**: 14
- **Reference**: [libs/partners/anthropic/langchain_anthropic/output_parsers.py:14](../libs/partners/anthropic/langchain_anthropic/output_parsers_docs.md)
- **Methods**: `parse_result`, `_pydantic_parse`

### Functions

#### `_extract_tool_calls_from_message`

- **Type**: function
- **Description**: Extract tool calls from a list of content blocks.
- **Line**: 73
- **Reference**: [libs/partners/anthropic/langchain_anthropic/output_parsers.py:73](../libs/partners/anthropic/langchain_anthropic/output_parsers_docs.md)
- **Arguments**: `message`

#### `_pydantic_parse`

- **Type**: function
- **Description**: Function: _pydantic_parse
- **Line**: 66
- **Reference**: [libs/partners/anthropic/langchain_anthropic/output_parsers.py:66](../libs/partners/anthropic/langchain_anthropic/output_parsers_docs.md)
- **Arguments**: `self`, `tool_call`

#### `extract_tool_calls`

- **Type**: function
- **Description**: Extract tool calls from a list of content blocks.
- **Line**: 80
- **Reference**: [libs/partners/anthropic/langchain_anthropic/output_parsers.py:80](../libs/partners/anthropic/langchain_anthropic/output_parsers_docs.md)
- **Arguments**: `content`

#### `parse_result`

- **Type**: function
- **Description**: Parse a list of candidate model Generations into a specific format.

Args:
    result: A list of `Generation` to be parsed. The Generations are assumed
        to be different candidate outputs for a 
- **Line**: 28
- **Reference**: [libs/partners/anthropic/langchain_anthropic/output_parsers.py:28](../libs/partners/anthropic/langchain_anthropic/output_parsers_docs.md)
- **Arguments**: `self`, `result`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

#### `langchain_core.messages.tool.tool_call`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.tool.tool_call

#### `langchain_core.output_parsers.BaseGenerationOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseGenerationOutputParser

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `BaseGenerationOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Generations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Structured`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `args_only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `candidate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `cls_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `complete`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `continue`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `enumerate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `first`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `first_tool_only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `forbid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/output_parsers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
