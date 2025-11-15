# Keywords: libs/langchain/langchain_classic/agents/loading.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/loading.py`.

---

### Functions

#### `_load_agent_from_file`

- **Type**: function
- **Description**: Load agent from file.
- **Line**: 129
- **Reference**: [libs/langchain/langchain_classic/agents/loading.py:129](../libs/langchain/langchain_classic/agents/loading_docs.md)
- **Arguments**: `file`

#### `_load_agent_from_tools`

- **Type**: function
- **Description**: Function: _load_agent_from_tools
- **Line**: 22
- **Reference**: [libs/langchain/langchain_classic/agents/loading.py:22](../libs/langchain/langchain_classic/agents/loading_docs.md)
- **Arguments**: `config`, `llm`, `tools`

#### `load_agent`

- **Type**: function
- **Description**: Unified method for loading an agent from LangChainHub or local fs.

Args:
    path: Path to the agent file.
    kwargs: Additional keyword arguments passed to the agent executor.

Returns:
    An agen
- **Line**: 102
- **Reference**: [libs/langchain/langchain_classic/agents/loading.py:102](../libs/langchain/langchain_classic/agents/loading_docs.md)
- **Arguments**: `path`

#### `load_agent_from_config`

- **Type**: function
- **Description**: Load agent from Config Dict.

Args:
    config: Config dict to load agent from.
    llm: Language model to use as the agent.
    tools: List of tools this agent has access to.
    kwargs: Additional k
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/agents/loading.py:39](../libs/langchain/langchain_classic/agents/loading_docs.md)
- **Arguments**: `config`, `llm`, `tools`

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.agents.agent.BaseMultiActionAgent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.BaseMultiActionAgent

#### `langchain_classic.agents.agent.BaseSingleActionAgent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.BaseSingleActionAgent

#### `langchain_classic.agents.types.AGENT_TO_CLASS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.types.AGENT_TO_CLASS

#### `langchain_classic.chains.loading.load_chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.loading.load_chain

#### `langchain_classic.chains.loading.load_chain_from_config`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.loading.load_chain_from_config

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.tools.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.Tool

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `yaml`

- **Type**: import
- **Description**: Imported module or function: yaml

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `BaseMultiActionAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `BaseSingleActionAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Functionality`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `LangChainHub`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Loading`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Unified`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `_type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `agent_cls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `attempted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `combined_config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `config_type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/loading.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
