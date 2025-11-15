# Keywords: libs/langchain/langchain_classic/agents/conversational_chat/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/conversational_chat/base.py`.

---

### Classs

#### `ConversationalChatAgent`

- **Type**: class
- **Description**: An agent designed to hold a conversation in addition to using tools.
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:37](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Methods**: `_get_default_output_parser`, `_agent_type`, `observation_prefix`, `llm_prefix`, `_validate_tools`, `create_prompt`, `_construct_scratchpad`, `from_llm_and_tools`

### Functions

#### `_agent_type`

- **Type**: function
- **Description**: Function: _agent_type
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:51](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `self`

#### `_construct_scratchpad`

- **Type**: function
- **Description**: Construct the scratchpad that lets the agent continue its thought process.
- **Line**: 120
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:120](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `self`, `intermediate_steps`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Function: _get_default_output_parser
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:47](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `cls`

#### `_validate_tools`

- **Type**: function
- **Description**: Function: _validate_tools
- **Line**: 73
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:73](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_prompt`

- **Type**: function
- **Description**: Create a prompt for the agent.

Args:
    tools: The tools to use.
    system_message: The `SystemMessage` to use.
    human_message: The `HumanMessage` to use.
    input_variables: The input variable
- **Line**: 78
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:78](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `cls`, `tools`, `system_message`, `human_message`, `input_variables`, `output_parser`

#### `from_llm_and_tools`

- **Type**: function
- **Description**: Construct an agent from an LLM and tools.

Args:
    llm: The language model to use.
    tools: A list of tools to use.
    callback_manager: The callback manager to use.
    output_parser: The output
- **Line**: 135
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:135](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `cls`, `llm`, `tools`, `callback_manager`, `output_parser`, `system_message`, `human_message`, `input_variables`

#### `llm_prefix`

- **Type**: function
- **Description**: Prefix to append the llm call with.

Returns:
    "Thought: "
- **Line**: 64
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:64](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `self`

#### `observation_prefix`

- **Type**: function
- **Description**: Prefix to append the observation with.

Returns:
    "Observation: "
- **Line**: 55
- **Reference**: [libs/langchain/langchain_classic/agents/conversational_chat/base.py:55](../libs/langchain/langchain_classic/agents/conversational_chat/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.agent.Agent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.Agent

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.conversational_chat.output_parser.ConvoOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational_chat.output_parser.ConvoOutputParser

#### `langchain_classic.agents.conversational_chat.prompt.PREFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational_chat.prompt.PREFIX

#### `langchain_classic.agents.conversational_chat.prompt.SUFFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational_chat.prompt.SUFFIX

#### `langchain_classic.agents.conversational_chat.prompt.TEMPLATE_TOOL_RESPONSE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational_chat.prompt.TEMPLATE_TOOL_RESPONSE

#### `langchain_classic.agents.utils.validate_tools_single_input`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.utils.validate_tools_single_input

#### `langchain_classic.chains.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.LLMChain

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

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.prompts.chat.HumanMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.HumanMessagePromptTemplate

#### `langchain_core.prompts.chat.MessagesPlaceholder`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.MessagesPlaceholder

#### `langchain_core.prompts.chat.SystemMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.SystemMessagePromptTemplate

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `ConvoOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `PREFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `SUFFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `SystemMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Template`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `_output_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `agent_scratchpad`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `allowed_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational_chat/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
