# Keywords: libs/core/langchain_core/agents.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/agents.py`.

---

### Classs

#### `AgentAction`

- **Type**: class
- **Description**: Represents a request to execute an action by an agent.

The action consists of the name of the tool to execute and the input to pass
to the tool. The log is used to pass along extra information about 
- **Line**: 42
- **Reference**: [libs/core/langchain_core/agents.py:42](../libs/core/langchain_core/agents_docs.md)
- **Methods**: `__init__`, `is_lc_serializable`, `get_lc_namespace`, `messages`

#### `AgentActionMessageLog`

- **Type**: class
- **Description**: Representation of an action to be executed by an agent.

This is similar to `AgentAction`, but includes a message log consisting of
chat messages.

This is useful when working with `ChatModels`, and i
- **Line**: 100
- **Reference**: [libs/core/langchain_core/agents.py:100](../libs/core/langchain_core/agents_docs.md)
- **Methods**: 

#### `AgentFinish`

- **Type**: class
- **Description**: Final return value of an `ActionAgent`.

Agents return an `AgentFinish` when they have reached a stopping condition.
- **Line**: 140
- **Reference**: [libs/core/langchain_core/agents.py:140](../libs/core/langchain_core/agents_docs.md)
- **Methods**: `__init__`, `is_lc_serializable`, `get_lc_namespace`, `messages`

#### `AgentStep`

- **Type**: class
- **Description**: Result of running an `AgentAction`.
- **Line**: 126
- **Reference**: [libs/core/langchain_core/agents.py:126](../libs/core/langchain_core/agents_docs.md)
- **Methods**: `messages`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Override init to support instantiation by position for backward compat.
- **Line**: 160
- **Reference**: [libs/core/langchain_core/agents.py:160](../libs/core/langchain_core/agents_docs.md)
- **Arguments**: `self`, `return_values`, `log`

#### `_convert_agent_action_to_messages`

- **Type**: function
- **Description**: Convert an agent action to a message.

This code is used to reconstruct the original AI message from the agent action.

Args:
    agent_action: Agent action to convert.

Returns:
    AIMessage that co
- **Line**: 184
- **Reference**: [libs/core/langchain_core/agents.py:184](../libs/core/langchain_core/agents_docs.md)
- **Arguments**: `agent_action`

#### `_convert_agent_observation_to_messages`

- **Type**: function
- **Description**: Convert an agent action to a message.

This code is used to reconstruct the original AI message from the agent action.

Args:
    agent_action: Agent action to convert.
    observation: Observation to
- **Line**: 202
- **Reference**: [libs/core/langchain_core/agents.py:202](../libs/core/langchain_core/agents_docs.md)
- **Arguments**: `agent_action`, `observation`

#### `_create_function_message`

- **Type**: function
- **Description**: Convert agent action and observation into a function message.

Args:
    agent_action: the tool invocation request from the agent.
    observation: the result of the tool invocation.

Returns:
    `Fu
- **Line**: 227
- **Reference**: [libs/core/langchain_core/agents.py:227](../libs/core/langchain_core/agents_docs.md)
- **Arguments**: `agent_action`, `observation`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "agent"]`
- **Line**: 170
- **Reference**: [libs/core/langchain_core/agents.py:170](../libs/core/langchain_core/agents_docs.md)
- **Arguments**: `cls`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 165
- **Reference**: [libs/core/langchain_core/agents.py:165](../libs/core/langchain_core/agents_docs.md)
- **Arguments**: `cls`

#### `messages`

- **Type**: function
- **Description**: Messages that correspond to this observation.
- **Line**: 179
- **Reference**: [libs/core/langchain_core/agents.py:179](../libs/core/langchain_core/agents_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.load.serializable.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.serializable.Serializable

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.FunctionMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.FunctionMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `ActionAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Agents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `ChatModels`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Compared`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Representation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Represents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Second`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Similar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `actions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `agent_action`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py

#### `along`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/agents.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
