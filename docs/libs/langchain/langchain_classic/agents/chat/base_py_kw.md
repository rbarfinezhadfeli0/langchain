# Keywords: libs/langchain/langchain_classic/agents/chat/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/chat/base.py`.

---

### Classs

#### `ChatAgent`

- **Type**: class
- **Description**: Chat Agent.
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:36](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Methods**: `observation_prefix`, `llm_prefix`, `_construct_scratchpad`, `_get_default_output_parser`, `_validate_tools`, `_stop`, `create_prompt`, `from_llm_and_tools`, `_agent_type`

### Functions

#### `_agent_type`

- **Type**: function
- **Description**: Function: _agent_type
- **Line**: 177
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:177](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `self`

#### `_construct_scratchpad`

- **Type**: function
- **Description**: Function: _construct_scratchpad
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:52](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `self`, `intermediate_steps`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Function: _get_default_output_parser
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:70](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `cls`

#### `_stop`

- **Type**: function
- **Description**: Function: _stop
- **Line**: 79
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:79](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `self`

#### `_validate_tools`

- **Type**: function
- **Description**: Function: _validate_tools
- **Line**: 74
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:74](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_prompt`

- **Type**: function
- **Description**: Create a prompt from a list of tools.

Args:
    tools: A list of tools.
    system_message_prefix: The system message prefix.
    system_message_suffix: The system message suffix.
    human_message: 
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:83](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `cls`, `tools`, `system_message_prefix`, `system_message_suffix`, `human_message`, `format_instructions`, `input_variables`

#### `from_llm_and_tools`

- **Type**: function
- **Description**: Construct an agent from an LLM and tools.

Args:
    llm: The language model.
    tools: A list of tools.
    callback_manager: The callback manager.
    output_parser: The output parser.
    system_m
- **Line**: 123
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:123](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `cls`, `llm`, `tools`, `callback_manager`, `output_parser`, `system_message_prefix`, `system_message_suffix`, `human_message`, `format_instructions`, `input_variables`

#### `llm_prefix`

- **Type**: function
- **Description**: Prefix to append the llm call with.
- **Line**: 48
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:48](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `self`

#### `observation_prefix`

- **Type**: function
- **Description**: Prefix to append the observation with.
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/agents/chat/base.py:43](../libs/langchain/langchain_classic/agents/chat/base_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic._api.deprecation.AGENT_DEPRECATION_WARNING`

- **Type**: import
- **Description**: Imported module or function: langchain_classic._api.deprecation.AGENT_DEPRECATION_WARNING

#### `langchain_classic.agents.agent.Agent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.Agent

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.chat.output_parser.ChatOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.chat.output_parser.ChatOutputParser

#### `langchain_classic.agents.chat.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.chat.prompt.FORMAT_INSTRUCTIONS

#### `langchain_classic.agents.chat.prompt.HUMAN_MESSAGE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.chat.prompt.HUMAN_MESSAGE

#### `langchain_classic.agents.chat.prompt.SYSTEM_MESSAGE_PREFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.chat.prompt.SYSTEM_MESSAGE_PREFIX

#### `langchain_classic.agents.chat.prompt.SYSTEM_MESSAGE_SUFFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.chat.prompt.SYSTEM_MESSAGE_SUFFIX

#### `langchain_classic.agents.utils.validate_tools_single_input`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.utils.validate_tools_single_input

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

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

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `ChatOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `SystemMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `_output_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `agent_scratchpad`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `allowed_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `callback_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `class_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/chat/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
