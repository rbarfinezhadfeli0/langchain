# Keywords: libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/self_ask_with_search/base.py`.

---

### Classs

#### `SelfAskWithSearchAgent`

- **Type**: class
- **Description**: Agent for the self-ask-with-search paper.
- **Line**: 32
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:32](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Methods**: `_get_default_output_parser`, `_agent_type`, `create_prompt`, `_validate_tools`, `observation_prefix`, `llm_prefix`

#### `SelfAskWithSearchChain`

- **Type**: class
- **Description**: [Deprecated] Chain that does self-ask with search.
- **Line**: 77
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:77](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Methods**: `__init__`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize only with an LLM and a search chain.
- **Line**: 80
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:80](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Arguments**: `self`, `llm`, `search_chain`

#### `_agent_type`

- **Type**: function
- **Description**: Return Identifier of an agent type.
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:43](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Arguments**: `self`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Function: _get_default_output_parser
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:39](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Arguments**: `cls`

#### `_validate_tools`

- **Type**: function
- **Description**: Function: _validate_tools
- **Line**: 54
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:54](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_prompt`

- **Type**: function
- **Description**: Prompt does not depend on tools.
- **Line**: 49
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:49](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_self_ask_with_search_agent`

- **Type**: function
- **Description**: Create an agent that uses self-ask with search prompting.

Args:
    llm: LLM to use as the agent.
    tools: List of tools. Should just be of length 1, with that tool having
        name `Intermediat
- **Line**: 97
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:97](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Arguments**: `llm`, `tools`, `prompt`

#### `llm_prefix`

- **Type**: function
- **Description**: Prefix to append the LLM call with.
- **Line**: 71
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:71](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
- **Arguments**: `self`

#### `observation_prefix`

- **Type**: function
- **Description**: Prefix to append the observation with.
- **Line**: 66
- **Reference**: [libs/langchain/langchain_classic/agents/self_ask_with_search/base.py:66](../libs/langchain/langchain_classic/agents/self_ask_with_search/base_docs.md)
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

#### `langchain_classic.agents.agent.AgentExecutor`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentExecutor

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.agent_types.AgentType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent_types.AgentType

#### `langchain_classic.agents.format_scratchpad.format_log_to_str`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.format_log_to_str

#### `langchain_classic.agents.self_ask_with_search.output_parser.SelfAskOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.self_ask_with_search.output_parser.SelfAskOutputParser

#### `langchain_classic.agents.self_ask_with_search.prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.self_ask_with_search.prompt.PROMPT

#### `langchain_classic.agents.utils.validate_tools_single_input`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.utils.validate_tools_single_input

#### `langchain_community.utilities.google_serper.GoogleSerperAPIWrapper`

- **Type**: import
- **Description**: Imported module or function: langchain_community.utilities.google_serper.GoogleSerperAPIWrapper

#### `langchain_community.utilities.searchapi.SearchApiAPIWrapper`

- **Type**: import
- **Description**: Imported module or function: langchain_community.utilities.searchapi.SearchApiAPIWrapper

#### `langchain_community.utilities.serpapi.SerpAPIWrapper`

- **Type**: import
- **Description**: Imported module or function: langchain_community.utilities.serpapi.SerpAPIWrapper

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_core.tools.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.Tool

### Identifiers

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Alan`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Ball`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Campbell`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Casino`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Craig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Craigslist`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `December`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Exactly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Follow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `George`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Give`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `GoogleSerperAPIWrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Identifier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Intermediate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Jaws`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Joseph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Martin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Mary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Muhammad`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Newmark`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py

#### `Royale`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/self_ask_with_search/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
