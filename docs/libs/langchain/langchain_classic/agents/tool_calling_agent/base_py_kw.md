# Keywords: libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/tool_calling_agent/base.py`.

---

### Functions

#### `create_tool_calling_agent`

- **Type**: function
- **Description**: Create an agent that uses tools.

Args:
    llm: LLM to use as the agent.
    tools: Tools this agent has access to.
    prompt: The prompt to use. See Prompt section below for more on the expected
  
- **Line**: 18
- **Reference**: [libs/langchain/langchain_classic/agents/tool_calling_agent/base.py:18](../libs/langchain/langchain_classic/agents/tool_calling_agent/base_docs.md)
- **Arguments**: `llm`, `tools`, `prompt`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.format_scratchpad.tools.format_to_tool_messages`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.tools.format_to_tool_messages

#### `langchain_classic.agents.output_parsers.tools.ToolsAgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.tools.ToolsAgentOutputParser

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Applies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Formatter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `FunctionMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Intermediate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `MessageFormatter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `ToolsAgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Troubleshooting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `Using`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `__str__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `actions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `agent_executor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `agent_scratchpad`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `assign`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `assist`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `bind_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `chat_history`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py

#### `claude`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/tool_calling_agent/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
