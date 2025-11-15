# Keywords: libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py`.

---

### Classs

#### `LLMSummarizationCheckerChain`

- **Type**: class
- **Description**: Chain for question-answering with self-verification.

Example:
    ```python
    from langchain_openai import OpenAI
    from langchain_classic.chains import LLMSummarizationCheckerChain

    model = 
- **Line**: 78
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:78](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
- **Methods**: `_raise_deprecation`, `input_keys`, `output_keys`, `_call`, `_chain_type`, `from_llm`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 145
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:145](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 178
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:178](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
- **Arguments**: `self`

#### `_load_sequential_chain`

- **Type**: function
- **Description**: Function: _load_sequential_chain
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:27](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
- **Arguments**: `llm`, `create_assertions_prompt`, `check_assertions_prompt`, `revised_summary_prompt`, `are_all_true_prompt`

#### `_raise_deprecation`

- **Type**: function
- **Description**: Function: _raise_deprecation
- **Line**: 116
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:116](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
- **Arguments**: `cls`, `values`

#### `from_llm`

- **Type**: function
- **Description**: Create a LLMSummarizationCheckerChain from a language model.

Args:
    llm: a language model
    create_assertions_prompt: prompt to create assertions
    check_assertions_prompt: prompt to check ass
- **Line**: 182
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:182](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
- **Arguments**: `cls`, `llm`, `create_assertions_prompt`, `check_assertions_prompt`, `revised_summary_prompt`, `are_all_true_prompt`, `verbose`

#### `input_keys`

- **Type**: function
- **Description**: Return the singular input key.
- **Line**: 136
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:136](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return the singular output key.
- **Line**: 141
- **Reference**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py:141](../libs/langchain/langchain_classic/chains/llm_summarization_checker/base_docs.md)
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

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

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
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Directly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `SequentialChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `__file__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `all_true`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `are_all_true_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `assertions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `chain_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `check_assertions_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py

#### `check_facts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm_summarization_checker/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
