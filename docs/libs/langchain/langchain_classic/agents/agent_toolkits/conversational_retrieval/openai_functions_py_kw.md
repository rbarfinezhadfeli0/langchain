# Keywords: libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py`.

---

### Functions

#### `_get_default_system_message`

- **Type**: function
- **Description**: Function: _get_default_system_message
- **Line**: 17
- **Reference**: [libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py:17](../libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions_docs.md)
- **Arguments**: 

#### `create_conversational_retrieval_agent`

- **Type**: function
- **Description**: A convenience method for creating a conversational retrieval agent.

Args:
    llm: The language model to use, should be `ChatOpenAI`
    tools: A list of tools the agent has access to
    remember_in
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py:27](../libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions_docs.md)
- **Arguments**: `llm`, `tools`, `remember_intermediate_steps`, `memory_key`, `system_message`, `verbose`, `max_token_limit`

### Imports

#### `langchain_classic.agents.agent.AgentExecutor`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentExecutor

#### `langchain_classic.agents.openai_functions_agent.agent_token_buffer_memory.AgentTokenBufferMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.openai_functions_agent.agent_token_buffer_memory.AgentTokenBufferMemory

#### `langchain_classic.agents.openai_functions_agent.base.OpenAIFunctionsAgent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.openai_functions_agent.base.OpenAIFunctionsAgent

#### `langchain_classic.base_memory.BaseMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.base_memory.BaseMemory

#### `langchain_classic.memory.token_buffer.ConversationTokenBufferMemory`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.memory.token_buffer.ConversationTokenBufferMemory

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.prompts.chat.MessagesPlaceholder`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.MessagesPlaceholder

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `AgentTokenBufferMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `BaseMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `ConversationTokenBufferMemory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `Feel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `Intermediate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `OpenAIFunctionsAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `_system_message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `agent_token_buffer_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `appropriately`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `around`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `base_memory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `benefit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `best`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `chat_history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `conversational`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `create_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `creating`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `downside`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `executor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py

#### `extra_prompt_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent_toolkits/conversational_retrieval/openai_functions.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
