# Keywords: libs/langchain/langchain_classic/chains/qa_generation/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/qa_generation/base.py`.

---

### Classs

#### `QAGenerationChain`

- **Type**: class
- **Description**: Base class for question-answer generation chains.

This class is deprecated. See below for an alternative implementation.

Advantages of this implementation include:

- Supports async and streaming;
-
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/chains/qa_generation/base.py:27](../libs/langchain/langchain_classic/chains/qa_generation/base_docs.md)
- **Methods**: `from_llm`, `_chain_type`, `input_keys`, `output_keys`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 116
- **Reference**: [libs/langchain/langchain_classic/chains/qa_generation/base.py:116](../libs/langchain/langchain_classic/chains/qa_generation/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 103
- **Reference**: [libs/langchain/langchain_classic/chains/qa_generation/base.py:103](../libs/langchain/langchain_classic/chains/qa_generation/base_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Create a QAGenerationChain from a language model.

Args:
    llm: a language model
    prompt: a prompt template
    **kwargs: additional arguments

Returns:
    a QAGenerationChain class
- **Line**: 82
- **Reference**: [libs/langchain/langchain_classic/chains/qa_generation/base.py:82](../libs/langchain/langchain_classic/chains/qa_generation/base_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`

#### `input_keys`

- **Type**: function
- **Description**: Function: input_keys
- **Line**: 108
- **Reference**: [libs/langchain/langchain_classic/chains/qa_generation/base.py:108](../libs/langchain/langchain_classic/chains/qa_generation/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Function: output_keys
- **Line**: 113
- **Reference**: [libs/langchain/langchain_classic/chains/qa_generation/base.py:113](../libs/langchain/langchain_classic/chains/qa_generation/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.qa_generation.prompt.PROMPT_SELECTOR`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_generation.prompt.PROMPT_SELECTOR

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

#### `langchain_text_splitters.RecursiveCharacterTextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.RecursiveCharacterTextSplitter

#### `langchain_text_splitters.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.TextSplitter

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Advantages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `JSONPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `JsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `RecursiveCharacterTextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `RunnableEach`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `RunnableParallel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Supports`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Surfaces`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `Text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `TextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `bound`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `chunk_overlap`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_generation/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
