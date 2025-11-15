# Keywords: libs/langchain/langchain_classic/agents/json_chat/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/json_chat/base.py`.

---

### Functions

#### `create_json_chat_agent`

- **Type**: function
- **Description**: Create an agent that uses JSON to format its logic, build for Chat Models.

Args:
    llm: LLM to use as the agent.
    tools: Tools this agent has access to.
    prompt: The prompt to use. See Prompt
- **Line**: 14
- **Reference**: [libs/langchain/langchain_classic/agents/json_chat/base.py:14](../libs/langchain/langchain_classic/agents/json_chat/base_docs.md)
- **Arguments**: `llm`, `tools`, `prompt`, `stop_sequence`, `tools_renderer`, `template_tool_response`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.format_scratchpad.format_log_to_messages`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.format_log_to_messages

#### `langchain_classic.agents.json_chat.prompt.TEMPLATE_TOOL_RESPONSE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.json_chat.prompt.TEMPLATE_TOOL_RESPONSE

#### `langchain_classic.agents.output_parsers.JSONAgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.JSONAgentOutputParser

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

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

#### `langchain_core.tools.render.ToolsRenderer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.render.ToolsRenderer

#### `langchain_core.tools.render.render_text_description`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.render.render_text_description

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Additionally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Contains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `FORMAT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `INPUT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `INSTRUCTIONS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `JSONAgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `NOTHING`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Option`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Overall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `RESPONSE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `TOOLS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Template`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `Tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py

#### `ToolsRenderer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/json_chat/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
