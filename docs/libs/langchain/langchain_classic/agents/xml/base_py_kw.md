# Keywords: libs/langchain/langchain_classic/agents/xml/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/xml/base.py`.

---

### Classs

#### `XMLAgent`

- **Type**: class
- **Description**: Agent that uses XML tags.

Args:
    tools: list of tools the agent can choose from
    llm_chain: The LLMChain to call to predict the next action

Examples:
    ```python
    from langchain_classic.a
- **Line**: 23
- **Reference**: [libs/langchain/langchain_classic/agents/xml/base.py:23](../libs/langchain/langchain_classic/agents/xml/base_docs.md)
- **Methods**: `input_keys`, `get_default_prompt`, `get_default_output_parser`, `plan`

### Functions

#### `create_xml_agent`

- **Type**: function
- **Description**: Create an agent that uses XML to format its logic.

Args:
    llm: LLM to use as the agent.
    tools: Tools this agent has access to.
    prompt: The prompt to use, must have input keys
        `tool
- **Line**: 115
- **Reference**: [libs/langchain/langchain_classic/agents/xml/base.py:115](../libs/langchain/langchain_classic/agents/xml/base_docs.md)
- **Arguments**: `llm`, `tools`, `prompt`, `tools_renderer`

#### `get_default_output_parser`

- **Type**: function
- **Description**: Return an XMLAgentOutputParser.
- **Line**: 60
- **Reference**: [libs/langchain/langchain_classic/agents/xml/base.py:60](../libs/langchain/langchain_classic/agents/xml/base_docs.md)
- **Arguments**: 

#### `get_default_prompt`

- **Type**: function
- **Description**: Return the default prompt for the XML agent.
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/agents/xml/base.py:52](../libs/langchain/langchain_classic/agents/xml/base_docs.md)
- **Arguments**: 

#### `input_keys`

- **Type**: function
- **Description**: Function: input_keys
- **Line**: 48
- **Reference**: [libs/langchain/langchain_classic/agents/xml/base.py:48](../libs/langchain/langchain_classic/agents/xml/base_docs.md)
- **Arguments**: `self`

#### `plan`

- **Type**: function
- **Description**: Function: plan
- **Line**: 65
- **Reference**: [libs/langchain/langchain_classic/agents/xml/base.py:65](../libs/langchain/langchain_classic/agents/xml/base_docs.md)
- **Arguments**: `self`, `intermediate_steps`, `callbacks`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.agent.BaseSingleActionAgent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.BaseSingleActionAgent

#### `langchain_classic.agents.format_scratchpad.format_xml`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.format_xml

#### `langchain_classic.agents.output_parsers.XMLAgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.XMLAgentOutputParser

#### `langchain_classic.agents.xml.prompt.agent_instructions`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.xml.prompt.agent_instructions

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.base.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.base.BasePromptTemplate

#### `langchain_core.prompts.chat.AIMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.AIMessagePromptTemplate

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
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `AIMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `BaseSingleActionAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Begin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Help`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Notice`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Previous`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `Tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `ToolsRenderer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `XMLAgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py

#### `acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/xml/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
