# Keywords: libs/langchain/langchain_classic/chains/constitutional_ai/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/constitutional_ai/base.py`.

---

### Classs

#### `ConstitutionalChain`

- **Type**: class
- **Description**: Chain for applying constitutional principles.

!!! note
    This class is deprecated. See below for a replacement implementation using
    LangGraph. The benefits of this implementation are:

    - Us
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/chains/constitutional_ai/base.py:29](../libs/langchain/langchain_classic/chains/constitutional_ai/base_docs.md)
- **Methods**: `get_principles`, `from_llm`, `input_keys`, `output_keys`, `_call`, `_parse_critique`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 249
- **Reference**: [libs/langchain/langchain_classic/chains/constitutional_ai/base.py:249](../libs/langchain/langchain_classic/chains/constitutional_ai/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_parse_critique`

- **Type**: function
- **Description**: Function: _parse_critique
- **Line**: 326
- **Reference**: [libs/langchain/langchain_classic/chains/constitutional_ai/base.py:326](../libs/langchain/langchain_classic/chains/constitutional_ai/base_docs.md)
- **Arguments**: `output_string`

#### `from_llm`

- **Type**: function
- **Description**: Create a chain from an LLM.
- **Line**: 219
- **Reference**: [libs/langchain/langchain_classic/chains/constitutional_ai/base.py:219](../libs/langchain/langchain_classic/chains/constitutional_ai/base_docs.md)
- **Arguments**: `cls`, `llm`, `chain`, `critique_prompt`, `revision_prompt`

#### `get_principles`

- **Type**: function
- **Description**: Get constitutional principles by name.

Args:
    names: List of names of constitutional principles to retrieve.
        If `None` (Default), all principles are returned.
- **Line**: 204
- **Reference**: [libs/langchain/langchain_classic/chains/constitutional_ai/base.py:204](../libs/langchain/langchain_classic/chains/constitutional_ai/base_docs.md)
- **Arguments**: `cls`, `names`

#### `input_keys`

- **Type**: function
- **Description**: Input keys.
- **Line**: 238
- **Reference**: [libs/langchain/langchain_classic/chains/constitutional_ai/base.py:238](../libs/langchain/langchain_classic/chains/constitutional_ai/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Output keys.
- **Line**: 243
- **Reference**: [libs/langchain/langchain_classic/chains/constitutional_ai/base.py:243](../libs/langchain/langchain_classic/chains/constitutional_ai/base_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.constitutional_ai.models.ConstitutionalPrinciple`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.constitutional_ai.models.ConstitutionalPrinciple

#### `langchain_classic.chains.constitutional_ai.principles.PRINCIPLES`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.constitutional_ai.principles.PRINCIPLES

#### `langchain_classic.chains.constitutional_ai.prompts.CRITIQUE_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.constitutional_ai.prompts.CRITIQUE_PROMPT

#### `langchain_classic.chains.constitutional_ai.prompts.REVISION_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.constitutional_ai.prompts.REVISION_PROMPT

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

### Identifiers

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Applying`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `ConstitutionalPrinciple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Critique`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Easier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Give`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Initial`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `PRINCIPLES`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Request`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Revise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Revision`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `START`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `State`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `StateGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Support`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Tell`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Tuple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Updated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/constitutional_ai/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
