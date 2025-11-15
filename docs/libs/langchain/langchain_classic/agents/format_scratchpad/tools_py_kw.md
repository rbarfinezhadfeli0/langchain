# Keywords: libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/format_scratchpad/tools.py`.

---

### Functions

#### `_create_tool_message`

- **Type**: function
- **Description**: Convert agent action and observation into a tool message.

Args:
    agent_action: the tool invocation request from the agent.
    observation: the result of the tool invocation.

Returns:
    ToolMes
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/agents/format_scratchpad/tools.py:18](../libs/langchain/langchain_classic/agents/format_scratchpad/tools_docs.md)
- **Arguments**: `agent_action`, `observation`

#### `format_to_tool_messages`

- **Type**: function
- **Description**: Convert (AgentAction, tool output) tuples into `ToolMessage` objects.

Args:
    intermediate_steps: Steps the LLM has taken to date, along with observations.

Returns:
    list of messages to send to
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/agents/format_scratchpad/tools.py:51](../libs/langchain/langchain_classic/agents/format_scratchpad/tools_docs.md)
- **Arguments**: `intermediate_steps`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.agents.output_parsers.tools.ToolAgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.tools.ToolAgentAction

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Steps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `ToolAgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `Unexpected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `_logger`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `agent_action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `along`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `converted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `converting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `corresponds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `date`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `dumps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `ensure_ascii`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `extend`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `intermediate_steps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `invocation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py

#### `message_log`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
