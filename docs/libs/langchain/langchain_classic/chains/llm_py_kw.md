# Keywords: libs/langchain/langchain_classic/chains/llm.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/llm.py`.

---

### Classs

#### `LLMChain`

- **Type**: class
- **Description**: Chain to run queries against LLMs.

This class is deprecated. See below for an example implementation using
LangChain runnables:

    ```python
    from langchain_core.output_parsers import StrOutputP
- **Line**: 45
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:45](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Methods**: `is_lc_serializable`, `input_keys`, `output_keys`, `_call`, `generate`, `prep_prompts`, `apply`, `_run_output_key`, `create_outputs`, `predict`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 112
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:112](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 406
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:406](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`

#### `_get_language_model`

- **Type**: function
- **Description**: Function: _get_language_model
- **Line**: 419
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:419](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `llm_like`

#### `_get_num_tokens`

- **Type**: function
- **Description**: Function: _get_num_tokens
- **Line**: 415
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:415](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`, `text`

#### `_parse_generation`

- **Type**: function
- **Description**: Function: _parse_generation
- **Line**: 380
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:380](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`, `generation`

#### `_run_output_key`

- **Type**: function
- **Description**: Function: _run_output_key
- **Line**: 275
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:275](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`

#### `apply`

- **Type**: function
- **Description**: Utilize the LLM generate method for speed gains.
- **Line**: 224
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:224](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`, `input_list`, `callbacks`

#### `apply_and_parse`

- **Type**: function
- **Description**: Call apply and then parse the results.
- **Line**: 366
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:366](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`, `input_list`, `callbacks`

#### `create_outputs`

- **Type**: function
- **Description**: Create outputs from response.
- **Line**: 278
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:278](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`, `llm_result`

#### `from_string`

- **Type**: function
- **Description**: Create LLMChain from LLM and template.
- **Line**: 410
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:410](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `cls`, `llm`, `template`

#### `generate`

- **Type**: function
- **Description**: Generate LLM result from inputs.
- **Line**: 120
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:120](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`, `input_list`, `run_manager`

#### `input_keys`

- **Type**: function
- **Description**: Will be whatever keys the prompt expects.
- **Line**: 101
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:101](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `self`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Function: is_lc_serializable
- **Line**: 78
- **Reference**: [libs/langchain/langchain_classic/chains/llm.py:78](../libs/langchain/langchain_classic/chains/llm_docs.md)
- **Arguments**: `cls`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.AsyncCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManager

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManager

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.language_models.LanguageModelInput`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelInput

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.output_parsers.BaseLLMOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseLLMOutputParser

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnableBinding`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableBinding

#### `langchain_core.runnables.RunnableBranch`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableBranch

#### `langchain_core.runnables.RunnableWithFallbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableWithFallbacks

#### `langchain_core.runnables.configurable.DynamicRunnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.configurable.DynamicRunnable

#### `langchain_core.utils.input.get_colored_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.input.get_colored_text

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `BaseLLMOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Completion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `DynamicRunnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Prepare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `RunnableBinding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `RunnableBranch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `RunnableSequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `RunnableWithFallbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Tell`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py

#### `Unable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/llm.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
