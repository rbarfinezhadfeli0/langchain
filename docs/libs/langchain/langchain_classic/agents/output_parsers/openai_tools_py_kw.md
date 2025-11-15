# Keywords: libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py`.

---

### Classs

#### `OpenAIToolsAgentOutputParser`

- **Type**: class
- **Description**: Parses a message into agent actions/finish.

Is meant to be used with OpenAI models, as it relies on the specific
tool_calls parameter from OpenAI to convey what tools to use.

If a tool_calls paramet
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py:39](../libs/langchain/langchain_classic/agents/output_parsers/openai_tools_docs.md)
- **Methods**: `_type`, `parse_result`, `parse`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py:52](../libs/langchain/langchain_classic/agents/output_parsers/openai_tools_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 69
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py:69](../libs/langchain/langchain_classic/agents/output_parsers/openai_tools_docs.md)
- **Arguments**: `self`, `text`

#### `parse_ai_message_to_openai_tool_action`

- **Type**: function
- **Description**: Parse an AI message potentially containing tool_calls.
- **Line**: 15
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py:15](../libs/langchain/langchain_classic/agents/output_parsers/openai_tools_docs.md)
- **Arguments**: `message`

#### `parse_result`

- **Type**: function
- **Description**: Function: parse_result
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py:56](../libs/langchain/langchain_classic/agents/output_parsers/openai_tools_docs.md)
- **Arguments**: `self`, `result`

### Imports

#### `langchain_classic.agents.agent.MultiActionAgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.MultiActionAgentOutputParser

#### `langchain_classic.agents.output_parsers.tools.ToolAgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.tools.ToolAgentAction

#### `langchain_classic.agents.output_parsers.tools.parse_ai_message_to_tool_action`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.tools.parse_ai_message_to_tool_action

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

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
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `MultiActionAgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `OpenAIToolAgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `Parses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `ToolAgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `actions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `convey`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `final_actions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `finish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `meant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `message_log`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `names`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `noqa`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `openai`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `output_parsers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py

#### `outputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/openai_tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
