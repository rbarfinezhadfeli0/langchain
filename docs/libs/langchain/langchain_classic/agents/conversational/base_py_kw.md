# Keywords: libs/langchain/langchain_classic/agents/conversational/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/conversational/base.py`.

---

### Classs

#### `ConversationalAgent`

- **Type**: class
- **Description**: An agent that holds a conversation in addition to using tools.
- **Line**: 34
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:34](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Methods**: `_get_default_output_parser`, `_agent_type`, `observation_prefix`, `llm_prefix`, `create_prompt`, `_validate_tools`, `from_llm_and_tools`

### Functions

#### `_agent_type`

- **Type**: function
- **Description**: Return Identifier of agent type.
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:52](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Arguments**: `self`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Function: _get_default_output_parser
- **Line**: 44
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:44](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Arguments**: `cls`, `ai_prefix`

#### `_validate_tools`

- **Type**: function
- **Description**: Function: _validate_tools
- **Line**: 116
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:116](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_prompt`

- **Type**: function
- **Description**: Create prompt in the style of the zero-shot agent.

Args:
    tools: List of tools the agent will have access to, used to format the
        prompt.
    prefix: String to put before the list of tools.
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:75](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Arguments**: `cls`, `tools`, `prefix`, `suffix`, `format_instructions`, `ai_prefix`, `human_prefix`, `input_variables`

#### `from_llm_and_tools`

- **Type**: function
- **Description**: Construct an agent from an LLM and tools.

Args:
    llm: The language model to use.
    tools: A list of tools to use.
    callback_manager: The callback manager to use.
    output_parser: The output
- **Line**: 121
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:121](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Arguments**: `cls`, `llm`, `tools`, `callback_manager`, `output_parser`, `prefix`, `suffix`, `format_instructions`, `ai_prefix`, `human_prefix`, `input_variables`

#### `llm_prefix`

- **Type**: function
- **Description**: Prefix to append the llm call with.

Returns:
    "Thought: "
- **Line**: 66
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:66](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Arguments**: `self`

#### `observation_prefix`

- **Type**: function
- **Description**: Prefix to append the observation with.

Returns:
    "Observation: "
- **Line**: 57
- **Reference**: [libs/langchain/langchain_classic/agents/conversational/base.py:57](../libs/langchain/langchain_classic/agents/conversational/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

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

#### `langchain_classic.agents.agent_types.AgentType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent_types.AgentType

#### `langchain_classic.agents.conversational.output_parser.ConvoOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational.output_parser.ConvoOutputParser

#### `langchain_classic.agents.conversational.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational.prompt.FORMAT_INSTRUCTIONS

#### `langchain_classic.agents.conversational.prompt.PREFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational.prompt.PREFIX

#### `langchain_classic.agents.conversational.prompt.SUFFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.conversational.prompt.SUFFIX

#### `langchain_classic.agents.utils.validate_tools_single_input`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.utils.validate_tools_single_input

#### `langchain_classic.chains.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.LLMChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.BaseCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackManager

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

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

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `ConvoOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Identifier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `PREFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `SUFFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `_output_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `addition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `agent_scratchpad`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `agent_types`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `ai_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `allowed_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `assembled`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/conversational/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
