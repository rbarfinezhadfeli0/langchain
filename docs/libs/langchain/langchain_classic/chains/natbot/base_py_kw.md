# Keywords: libs/langchain/langchain_classic/chains/natbot/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/natbot/base.py`.

---

### Classs

#### `NatBotChain`

- **Type**: class
- **Description**: Implement an LLM driven browser.

**Security Note**: This toolkit provides code to control a web-browser.

    The web-browser can be used to navigate to:

    - Any URL (including any internal networ
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:29](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Methods**: `_raise_deprecation`, `from_default`, `from_llm`, `input_keys`, `output_keys`, `_call`, `execute`, `_chain_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 113
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:113](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 157
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:157](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `self`

#### `_raise_deprecation`

- **Type**: function
- **Description**: Function: _raise_deprecation
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:70](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `cls`, `values`

#### `execute`

- **Type**: function
- **Description**: Figure out next browser command to run.

Args:
    url: URL of the site currently on.
    browser_content: Content of the page as currently displayed by the browser.

Returns:
    Next browser command
- **Line**: 134
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:134](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `self`, `url`, `browser_content`

#### `from_default`

- **Type**: function
- **Description**: Load with default LLMChain.
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:83](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `cls`, `objective`

#### `from_llm`

- **Type**: function
- **Description**: Load from LLM.
- **Line**: 93
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:93](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `cls`, `llm`, `objective`

#### `input_keys`

- **Type**: function
- **Description**: Expect url and browser content.
- **Line**: 104
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:104](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return command.
- **Line**: 109
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/base.py:109](../libs/langchain/langchain_classic/chains/natbot/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.natbot.prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.natbot.prompt.PROMPT

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `warnings`

- **Type**: import
- **Description**: Imported module or function: warnings

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Control`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Directly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Exercise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Figure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Implement`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Importing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `NatBot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Next`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Objective`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `Security`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `URLs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `_inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `best_of`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `browser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `browser_content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py

#### `care`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
