# Keywords: libs/langchain/langchain_classic/hub.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/hub.py`.

---

### Functions

#### `_get_client`

- **Type**: function
- **Description**: Get a client for interacting with the LangChain Hub.

Attempts to use LangSmith client if available, otherwise falls back to
the legacy `langchainhub` client.

Args:
    api_key: API key to authentica
- **Line**: 14
- **Reference**: [libs/langchain/langchain_classic/hub.py:14](../libs/langchain/langchain_classic/hub_docs.md)
- **Arguments**: `api_key`, `api_url`

#### `pull`

- **Type**: function
- **Description**: Pull an object from the hub and returns it as a LangChain object.

Args:
    owner_repo_commit: The full name of the prompt to pull from in the format of
        `owner/prompt_name:commit_hash` or `ow
- **Line**: 111
- **Reference**: [libs/langchain/langchain_classic/hub.py:111](../libs/langchain/langchain_classic/hub_docs.md)
- **Arguments**: `owner_repo_commit`

#### `push`

- **Type**: function
- **Description**: Push an object to the hub and returns the URL it can be viewed at in a browser.

Args:
    repo_full_name: The full name of the prompt to push to in the format of
        `owner/prompt_name` or `promp
- **Line**: 55
- **Reference**: [libs/langchain/langchain_classic/hub.py:55](../libs/langchain/langchain_classic/hub_docs.md)
- **Arguments**: `repo_full_name`, `object`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.load.dump.dumps`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dump.dumps

#### `langchain_core.load.load.loads`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.load.loads

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchainhub.Client`

- **Type**: import
- **Description**: Imported module or function: langchainhub.Client

#### `langsmith.Client`

- **Type**: import
- **Description**: Imported module or function: langsmith.Client

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Attempts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `LangChainHubClient`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `LangSmithClient`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Pull`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Push`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `README`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Tags`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Then`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `api_url`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `associate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `authenticate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `browser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `commit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `commit_hash`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `dump`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `dumps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `falls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py

#### `full`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/hub.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
