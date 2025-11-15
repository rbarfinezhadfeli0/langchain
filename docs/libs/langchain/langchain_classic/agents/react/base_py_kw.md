# Keywords: libs/langchain/langchain_classic/agents/react/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/react/base.py`.

---

### Classs

#### `DocstoreExplorer`

- **Type**: class
- **Description**: Class to assist with exploration of a document store.
- **Line**: 89
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:89](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Methods**: `__init__`, `search`, `lookup`, `_summary`, `_paragraphs`

#### `ReActChain`

- **Type**: class
- **Description**: [Deprecated] Chain that implements the ReAct paper.
- **Line**: 170
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:170](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Methods**: `__init__`

#### `ReActDocstoreAgent`

- **Type**: class
- **Description**: Agent for the ReAct chain.
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:36](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Methods**: `_get_default_output_parser`, `_agent_type`, `create_prompt`, `_validate_tools`, `observation_prefix`, `_stop`, `llm_prefix`

#### `ReActTextWorldAgent`

- **Type**: class
- **Description**: Agent for the ReAct TextWorld chain.
- **Line**: 143
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:143](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Methods**: `create_prompt`, `_validate_tools`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize with the LLM and a docstore.
- **Line**: 173
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:173](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`, `llm`, `docstore`

#### `_agent_type`

- **Type**: function
- **Description**: Return Identifier of an agent type.
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:47](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Function: _get_default_output_parser
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:43](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `cls`

#### `_paragraphs`

- **Type**: function
- **Description**: Function: _paragraphs
- **Line**: 131
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:131](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`

#### `_stop`

- **Type**: function
- **Description**: Function: _stop
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:75](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`

#### `_summary`

- **Type**: function
- **Description**: Function: _summary
- **Line**: 127
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:127](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`

#### `_validate_tools`

- **Type**: function
- **Description**: Function: _validate_tools
- **Line**: 153
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:153](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `create_prompt`

- **Type**: function
- **Description**: Return default prompt.
- **Line**: 148
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:148](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `cls`, `tools`

#### `llm_prefix`

- **Type**: function
- **Description**: Prefix to append the LLM call with.
- **Line**: 79
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:79](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`

#### `lookup`

- **Type**: function
- **Description**: Lookup a term in document (if saved).
- **Line**: 108
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:108](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`, `term`

#### `observation_prefix`

- **Type**: function
- **Description**: Prefix to append the observation with.
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:70](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`

#### `search`

- **Type**: function
- **Description**: Search for a term in the docstore, and if found save.
- **Line**: 99
- **Reference**: [libs/langchain/langchain_classic/agents/react/base.py:99](../libs/langchain/langchain_classic/agents/react/base_docs.md)
- **Arguments**: `self`, `term`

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

#### `langchain_classic.agents.agent.AgentExecutor`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentExecutor

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.agent_types.AgentType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent_types.AgentType

#### `langchain_classic.agents.react.output_parser.ReActOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.react.output_parser.ReActOutputParser

#### `langchain_classic.agents.react.textworld_prompt.TEXTWORLD_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.react.textworld_prompt.TEXTWORLD_PROMPT

#### `langchain_classic.agents.react.wiki_prompt.WIKI_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.react.wiki_prompt.WIKI_PROMPT

#### `langchain_classic.agents.utils.validate_tools_single_input`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.utils.validate_tools_single_input

#### `langchain_community.docstore.base.Docstore`

- **Type**: import
- **Description**: Imported module or function: langchain_community.docstore.base.Docstore

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_core.tools.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.Tool

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Docstore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Exactly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Identifier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Lookup`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `More`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Play`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `ReAct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `ReActOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Results`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `TextWorld`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `agent_types`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `arxiv`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `assist`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
