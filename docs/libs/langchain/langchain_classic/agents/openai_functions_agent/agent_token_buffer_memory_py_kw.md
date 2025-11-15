# Keywords: libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py`.

---

### Classs

#### `AgentTokenBufferMemory`

- **Type**: class
- **Description**: Memory used to save agent output AND intermediate steps.

Args:
    human_prefix: Prefix for human messages.
    ai_prefix: Prefix for AI messages.
    llm: Language model.
    memory_key: Key to save
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py:16](../libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory_docs.md)
- **Methods**: `buffer`, `memory_variables`, `load_memory_variables`, `save_context`

### Functions

#### `buffer`

- **Type**: function
- **Description**: String buffer of memory.
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py:46](../libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory_docs.md)
- **Arguments**: `self`

#### `load_memory_variables`

- **Type**: function
- **Description**: Return history buffer.

Args:
    inputs: Inputs to the agent.

Returns:
    A dictionary with the history buffer.
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py:56](../libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory_docs.md)
- **Arguments**: `self`, `inputs`

#### `memory_variables`

- **Type**: function
- **Description**: Always return list of memory variables.
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py:51](../libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory_docs.md)
- **Arguments**: `self`

#### `save_context`

- **Type**: function
- **Description**: Save context from this conversation to buffer. Pruned.

Args:
    inputs: Inputs to the agent.
    outputs: Outputs from the agent.
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py:75](../libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory_docs.md)
- **Arguments**: `self`, `inputs`, `outputs`

### Imports

#### `langchain_classic.agents.format_scratchpad.format_to_openai_function_messages`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.format_to_openai_function_messages

#### `langchain_classic.agents.format_scratchpad.format_to_tool_messages`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.format_to_tool_messages

#### `langchain_classic.memory.chat_memory.BaseChatMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.chat_memory.BaseChatMemory

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `BaseChatMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Once`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Outputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Prune`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Pruned`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `_get_input_output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `add_message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `add_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `ai_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `chat_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `curr_buffer_length`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `exceeds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `final_buffer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `format_as_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `format_scratchpad`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `format_to_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `format_to_openai_function_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `format_to_tool_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `get_buffer_string`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `get_num_tokens_from_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py

#### `history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/agent_token_buffer_memory.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
