# Keywords: libs/langchain/langchain_classic/agents/mrkl/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/mrkl/base.py`.

---

### Classs

#### `ChainConfig`

- **Type**: class
- **Description**: Configuration for a chain to use in MRKL system.

Args:
    action_name: Name of the action.
    action: Action function to call.
    action_description: Description of the action.
- **Line**: 26
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:26](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Methods**: 

#### `MRKLChain`

- **Type**: class
- **Description**: Chain that implements the MRKL system.
- **Line**: 184
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:184](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Methods**: `from_chains`

#### `ZeroShotAgent`

- **Type**: class
- **Description**: Agent for the MRKL chain.

Args:
    output_parser: Output parser for the agent.
- **Line**: 45
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:45](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Methods**: `_get_default_output_parser`, `_agent_type`, `observation_prefix`, `llm_prefix`, `create_prompt`, `from_llm_and_tools`, `_validate_tools`

### Functions

#### `_agent_type`

- **Type**: function
- **Description**: Return Identifier of agent type.
- **Line**: 60
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:60](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `self`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Function: _get_default_output_parser
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:56](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `cls`

#### `_validate_tools`

- **Type**: function
- **Description**: Function: _validate_tools
- **Line**: 162
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:162](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_prompt`

- **Type**: function
- **Description**: Create prompt in the style of the zero shot agent.

Args:
    tools: List of tools the agent will have access to, used to format the
        prompt.
    prefix: String to put before the list of tools.
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:83](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `cls`, `tools`, `prefix`, `suffix`, `format_instructions`, `input_variables`

#### `from_chains`

- **Type**: function
- **Description**: User-friendly way to initialize the MRKL chain.

This is intended to be an easy way to get up and running with the
MRKL chain.

Args:
    llm: The LLM to use as the agent LLM.
    chains: The chains t
- **Line**: 188
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:188](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `cls`, `llm`, `chains`

#### `from_llm_and_tools`

- **Type**: function
- **Description**: Construct an agent from an LLM and tools.

Args:
    llm: The LLM to use as the agent LLM.
    tools: The tools to use.
    callback_manager: The callback manager to use.
    output_parser: The output
- **Line**: 114
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:114](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `cls`, `llm`, `tools`, `callback_manager`, `output_parser`, `prefix`, `suffix`, `format_instructions`, `input_variables`

#### `llm_prefix`

- **Type**: function
- **Description**: Prefix to append the llm call with.

Returns:
    "Thought: "
- **Line**: 74
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:74](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `self`

#### `observation_prefix`

- **Type**: function
- **Description**: Prefix to append the observation with.

Returns:
    "Observation: "
- **Line**: 65
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/base.py:65](../libs/langchain/langchain_classic/agents/mrkl/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic._api.deprecation.AGENT_DEPRECATION_WARNING`

- **Type**: import
- **Description**: Imported module or function: langchain_classic._api.deprecation.AGENT_DEPRECATION_WARNING

#### `langchain_classic.agents.agent.Agent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.Agent

#### `langchain_classic.agents.agent.AgentExecutor`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentExecutor

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.agent_types.AgentType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent_types.AgentType

#### `langchain_classic.agents.mrkl.output_parser.MRKLOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.output_parser.MRKLOutputParser

#### `langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS

#### `langchain_classic.agents.mrkl.prompt.PREFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.prompt.PREFIX

#### `langchain_classic.agents.mrkl.prompt.SUFFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.prompt.SUFFIX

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

#### `langchain_core.tools.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.Tool

#### `langchain_core.tools.render.render_text_description`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.render.render_text_description

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.NamedTuple`

- **Type**: import
- **Description**: Imported module or function: typing.NamedTuple

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Identifier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `MRKL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `MRKLOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `NamedTuple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `PREFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `SUFFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `_output_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `action_description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py

#### `action_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
