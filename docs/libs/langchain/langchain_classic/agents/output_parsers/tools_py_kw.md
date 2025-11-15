# Keywords: libs/langchain/langchain_classic/agents/output_parsers/tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/output_parsers/tools.py`.

---

### Classs

#### `ToolAgentAction`

- **Type**: class
- **Description**: Tool agent action.
- **Line**: 17
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/tools.py:17](../libs/langchain/langchain_classic/agents/output_parsers/tools_docs.md)
- **Methods**: 

#### `ToolsAgentOutputParser`

- **Type**: class
- **Description**: Parses a message into agent actions/finish.

If a tool_calls parameter is passed, then that is used to get
the tool names and tool inputs.

If one is not passed, then the AIMessage is assumed to be th
- **Line**: 87
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/tools.py:87](../libs/langchain/langchain_classic/agents/output_parsers/tools_docs.md)
- **Methods**: `_type`, `parse_result`, `parse`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 97
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/tools.py:97](../libs/langchain/langchain_classic/agents/output_parsers/tools_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 114
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/tools.py:114](../libs/langchain/langchain_classic/agents/output_parsers/tools_docs.md)
- **Arguments**: `self`, `text`

#### `parse_ai_message_to_tool_action`

- **Type**: function
- **Description**: Parse an AI message potentially containing tool_calls.
- **Line**: 24
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/tools.py:24](../libs/langchain/langchain_classic/agents/output_parsers/tools_docs.md)
- **Arguments**: `message`

#### `parse_result`

- **Type**: function
- **Description**: Function: parse_result
- **Line**: 101
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/tools.py:101](../libs/langchain/langchain_classic/agents/output_parsers/tools_docs.md)
- **Arguments**: `self`, `result`

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `json.JSONDecodeError`

- **Type**: import
- **Description**: Imported module or function: json.JSONDecodeError

#### `langchain_classic.agents.agent.MultiActionAgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.MultiActionAgentOutputParser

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

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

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
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `AgentActionMessageLog`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Best`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `MultiActionAgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Open`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Parses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `__arg1`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `_tool_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `actions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `content_msg`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `effort`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
