# Keywords: libs/langchain/langchain_classic/chains/llm_checker/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/llm_checker/base.py`.

---

### Classs

#### `LLMCheckerChain`

- **Type**: class
- **Description**: Chain for question-answering with self-verification.

Example:
    ```python
    from langchain_openai import OpenAI
    from langchain_classic.chains import LLMCheckerChain

    model = OpenAI(temper
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:75](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
- **Methods**: `_raise_deprecation`, `input_keys`, `output_keys`, `_call`, `_chain_type`, `from_llm`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 149
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:149](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 164
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:164](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
- **Arguments**: `self`

#### `_load_question_to_checked_assertions_chain`

- **Type**: function
- **Description**: Function: _load_question_to_checked_assertions_chain
- **Line**: 25
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:25](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
- **Arguments**: `llm`, `create_draft_answer_prompt`, `list_assertions_prompt`, `check_assertions_prompt`, `revised_answer_prompt`

#### `_raise_deprecation`

- **Type**: function
- **Description**: Function: _raise_deprecation
- **Line**: 110
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:110](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
- **Arguments**: `cls`, `values`

#### `from_llm`

- **Type**: function
- **Description**: Create an LLMCheckerChain from a language model.

Args:
    llm: a language model
    create_draft_answer_prompt: prompt to create a draft answer
    list_assertions_prompt: prompt to list assertions

- **Line**: 168
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:168](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
- **Arguments**: `cls`, `llm`, `create_draft_answer_prompt`, `list_assertions_prompt`, `check_assertions_prompt`, `revised_answer_prompt`

#### `input_keys`

- **Type**: function
- **Description**: Return the singular input key.
- **Line**: 140
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:140](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return the singular output key.
- **Line**: 145
- **Reference**: [libs/langchain/langchain_classic/chains/llm_checker/base.py:145](../libs/langchain/langchain_classic/chains/llm_checker/base_docs.md)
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

#### `langchain_classic.chains.llm_checker.prompt.CHECK_ASSERTIONS_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm_checker.prompt.CHECK_ASSERTIONS_PROMPT

#### `langchain_classic.chains.llm_checker.prompt.CREATE_DRAFT_ANSWER_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm_checker.prompt.CREATE_DRAFT_ANSWER_PROMPT

#### `langchain_classic.chains.llm_checker.prompt.LIST_ASSERTIONS_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm_checker.prompt.LIST_ASSERTIONS_PROMPT

#### `langchain_classic.chains.llm_checker.prompt.REVISED_ANSWER_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm_checker.prompt.REVISED_ANSWER_PROMPT

#### `langchain_classic.chains.sequential.SequentialChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.sequential.SequentialChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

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
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Directly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `SequentialChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `assertions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `check_assertions_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `check_assertions_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `checked_assertions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `checker_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `corrective`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `create_draft_answer_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `create_draft_answer_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `draft`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py

#### `forbid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_checker/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
