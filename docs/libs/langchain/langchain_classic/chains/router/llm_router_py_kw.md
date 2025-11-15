# Keywords: libs/langchain/langchain_classic/chains/router/llm_router.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/router/llm_router.py`.

---

### Classs

#### `LLMRouterChain`

- **Type**: class
- **Description**: A router chain that uses an LLM chain to perform routing.

This class is deprecated. See below for a replacement, which offers several
benefits, including streaming and batch support.

Below is an exa
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:33](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Methods**: `_validate_prompt`, `input_keys`, `_validate_outputs`, `_call`, `from_llm`

#### `RouterOutputParser`

- **Type**: class
- **Description**: Parser for output of router chain in the multi-prompt chain.
- **Line**: 167
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:167](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Methods**: `parse`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 129
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:129](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_validate_outputs`

- **Type**: function
- **Description**: Function: _validate_outputs
- **Line**: 124
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:124](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Arguments**: `self`, `outputs`

#### `_validate_prompt`

- **Type**: function
- **Description**: Function: _validate_prompt
- **Line**: 107
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:107](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Convenience constructor.
- **Line**: 156
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:156](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`

#### `input_keys`

- **Type**: function
- **Description**: Will be whatever keys the LLM chain prompt expects.
- **Line**: 120
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:120](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 175
- **Reference**: [libs/langchain/langchain_classic/chains/router/llm_router.py:175](../libs/langchain/langchain_classic/chains/router/llm_router_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.LLMChain

#### `langchain_classic.chains.router.base.RouterChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.base.RouterChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.utils.json.parse_and_check_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_and_check_json_markdown

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `DEFAULT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Parsing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Route`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `RouteQuery`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `RouterChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `animal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `animals`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `apredict_and_parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `benefits`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py

#### `carrots`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/llm_router.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
