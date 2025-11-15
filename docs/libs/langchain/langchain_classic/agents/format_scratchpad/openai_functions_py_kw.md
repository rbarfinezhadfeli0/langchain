# Keywords: libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py`.

---

### Functions

#### `_convert_agent_action_to_messages`

- **Type**: function
- **Description**: Convert an agent action to a message.

This code is used to reconstruct the original AI message from the agent action.

Args:
    agent_action: Agent action to convert.
    observation: The result of 
- **Line**: 12
- **Reference**: [libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py:12](../libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions_docs.md)
- **Arguments**: `agent_action`, `observation`

#### `_create_function_message`

- **Type**: function
- **Description**: Convert agent action and observation into a function message.

Args:
    agent_action: the tool invocation request from the agent.
    observation: the result of the tool invocation.

Returns:
    Fun
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py:36](../libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions_docs.md)
- **Arguments**: `agent_action`, `observation`

#### `format_to_openai_function_messages`

- **Type**: function
- **Description**: Convert (AgentAction, tool output) tuples into FunctionMessages.

Args:
    intermediate_steps: Steps the LLM has taken to date, along with observations

Returns:
    list of messages to send to the L
- **Line**: 68
- **Reference**: [libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py:68](../libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions_docs.md)
- **Arguments**: `intermediate_steps`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentActionMessageLog`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentActionMessageLog

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.FunctionMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.FunctionMessage

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `AgentActionMessageLog`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `FunctionMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Steps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `Unexpected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `_logger`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `agent_action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `along`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `compatibility`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `converted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `converting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `corresponds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `date`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `dumps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `ensure_ascii`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `extend`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `format_to_openai_functions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `intermediate_steps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py

#### `into`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/format_scratchpad/openai_functions.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
