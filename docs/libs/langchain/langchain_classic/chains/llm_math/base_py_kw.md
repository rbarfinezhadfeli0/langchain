# Keywords: libs/langchain/langchain_classic/chains/llm_math/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/llm_math/base.py`.

---

### Classs

#### `LLMMathChain`

- **Type**: class
- **Description**: Chain that interprets a prompt and executes python code to do math.

!!! note
    This class is deprecated. See below for a replacement implementation using
    LangGraph. The benefits of this impleme
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:33](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Methods**: `_raise_deprecation`, `input_keys`, `output_keys`, `_evaluate_expression`, `_process_llm_result`, `_call`, `_chain_type`, `from_llm`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 268
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:268](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 297
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:297](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `self`

#### `_evaluate_expression`

- **Type**: function
- **Description**: Function: _evaluate_expression
- **Line**: 200
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:200](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `self`, `expression`

#### `_process_llm_result`

- **Type**: function
- **Description**: Function: _process_llm_result
- **Line**: 222
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:222](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `self`, `llm_output`, `run_manager`

#### `_raise_deprecation`

- **Type**: function
- **Description**: Function: _raise_deprecation
- **Line**: 169
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:169](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `cls`, `values`

#### `from_llm`

- **Type**: function
- **Description**: Create a LLMMathChain from a language model.

Args:
    llm: a language model
    prompt: a prompt template
    **kwargs: additional arguments
- **Line**: 301
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:301](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`

#### `input_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 191
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:191](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Expect output key.
- **Line**: 196
- **Reference**: [libs/langchain/langchain_classic/chains/llm_math/base.py:196](../libs/langchain/langchain_classic/chains/llm_math/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.llm_math.prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm_math.prompt.PROMPT

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `math`

- **Type**: import
- **Description**: Imported module or function: math

#### `numexpr`

- **Type**: import
- **Description**: Imported module or function: numexpr

### Identifiers

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `ChainState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Directly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Easier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Expression`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `F401`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `StateGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Support`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `ToolNode`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_math/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
