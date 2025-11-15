# Keywords: libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py`.

---

### Classs

#### `OpenAIFunctionsAgentOutputParser`

- **Type**: class
- **Description**: Parses a message into agent action/finish.

Is meant to be used with OpenAI models, as it relies on the specific
function_call parameter from OpenAI to convey what tools to use.

If a function_call pa
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py:16](../libs/langchain/langchain_classic/agents/output_parsers/openai_functions_docs.md)
- **Methods**: `_type`, `parse_ai_message`, `parse_result`, `parse`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py:29](../libs/langchain/langchain_classic/agents/output_parsers/openai_functions_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 96
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py:96](../libs/langchain/langchain_classic/agents/output_parsers/openai_functions_docs.md)
- **Arguments**: `self`, `text`

#### `parse_ai_message`

- **Type**: function
- **Description**: Parse an AI message.
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py:33](../libs/langchain/langchain_classic/agents/output_parsers/openai_functions_docs.md)
- **Arguments**: `message`

#### `parse_result`

- **Type**: function
- **Description**: Function: parse_result
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py:83](../libs/langchain/langchain_classic/agents/output_parsers/openai_functions_docs.md)
- **Arguments**: `self`, `result`

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `json.JSONDecodeError`

- **Type**: import
- **Description**: Imported module or function: json.JSONDecodeError

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentActionMessageLog`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentActionMessageLog

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `AgentActionMessageLog`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `Open`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `Parses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `__arg1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `_tool_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `content_msg`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `convey`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `encodes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `exists`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py

#### `expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_functions.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
