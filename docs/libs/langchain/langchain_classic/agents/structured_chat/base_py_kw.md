# Keywords: libs/langchain/langchain_classic/agents/structured_chat/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/structured_chat/base.py`.

---

### Classs

#### `StructuredChatAgent`

- **Type**: class
- **Description**: Structured Chat Agent.
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:39](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Methods**: `observation_prefix`, `llm_prefix`, `_construct_scratchpad`, `_validate_tools`, `_get_default_output_parser`, `_stop`, `create_prompt`, `from_llm_and_tools`, `_agent_type`

### Functions

#### `_agent_type`

- **Type**: function
- **Description**: Function: _agent_type
- **Line**: 162
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:162](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `self`

#### `_construct_scratchpad`

- **Type**: function
- **Description**: Function: _construct_scratchpad
- **Line**: 57
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:57](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `self`, `intermediate_steps`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Function: _get_default_output_parser
- **Line**: 79
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:79](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `cls`, `llm`

#### `_stop`

- **Type**: function
- **Description**: Function: _stop
- **Line**: 88
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:88](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `self`

#### `_validate_tools`

- **Type**: function
- **Description**: Function: _validate_tools
- **Line**: 74
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:74](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_prompt`

- **Type**: function
- **Description**: Function: create_prompt
- **Line**: 93
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:93](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `cls`, `tools`, `prefix`, `suffix`, `human_message_template`, `format_instructions`, `input_variables`, `memory_prompts`

#### `create_structured_chat_agent`

- **Type**: function
- **Description**: Create an agent aimed at supporting tools with multiple inputs.

Args:
    llm: LLM to use as the agent.
    tools: Tools this agent has access to.
    prompt: The prompt to use. See Prompt section be
- **Line**: 166
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:166](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `llm`, `tools`, `prompt`, `tools_renderer`

#### `from_llm_and_tools`

- **Type**: function
- **Description**: Construct an agent from an LLM and tools.
- **Line**: 122
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:122](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `cls`, `llm`, `tools`, `callback_manager`, `output_parser`, `prefix`, `suffix`, `human_message_template`, `format_instructions`, `input_variables`, `memory_prompts`

#### `llm_prefix`

- **Type**: function
- **Description**: Prefix to append the llm call with.
- **Line**: 53
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/base.py:53](../libs/langchain/langchain_classic/agents/structured_chat/base_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.agent.Agent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.Agent

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.format_scratchpad.format_log_to_str`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.format_log_to_str

#### `langchain_classic.agents.output_parsers.JSONAgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.JSONAgentOutputParser

#### `langchain_classic.agents.structured_chat.output_parser.StructuredChatOutputParserWithRetries`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.structured_chat.output_parser.StructuredChatOutputParserWithRetries

#### `langchain_classic.agents.structured_chat.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.structured_chat.prompt.FORMAT_INSTRUCTIONS

#### `langchain_classic.agents.structured_chat.prompt.PREFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.structured_chat.prompt.PREFIX

#### `langchain_classic.agents.structured_chat.prompt.SUFFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.structured_chat.prompt.SUFFIX

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.tools.render.render_text_description_and_args`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.tools.render.render_text_description_and_args

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.callbacks.BaseCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackManager

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.prompts.chat.HumanMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.HumanMessagePromptTemplate

#### `langchain_core.prompts.chat.SystemMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.SystemMessagePromptTemplate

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

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `ALWAYS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Begin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Follow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `INPUT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `JSONAgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `PREFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Provide`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Reminder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Respond`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py

#### `SUFFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
