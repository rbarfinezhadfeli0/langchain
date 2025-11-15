# Keywords: libs/langchain/langchain_classic/chains/flare/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/flare/base.py`.

---

### Classs

#### `FlareChain`

- **Type**: class
- **Description**: Flare chain.

Chain that combines a retriever, a question generator,
and a response generator.

See [Active Retrieval Augmented Generation](https://arxiv.org/abs/2305.06983) paper.
- **Line**: 97
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:97](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Methods**: `input_keys`, `output_keys`, `_do_generation`, `_do_retrieval`, `_call`, `from_llm`

#### `QuestionGeneratorChain`

- **Type**: class
- **Description**: Chain that generates questions from uncertain spans.
- **Line**: 41
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:41](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Methods**: `is_lc_serializable`, `input_keys`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 198
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:198](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_do_generation`

- **Type**: function
- **Description**: Function: _do_generation
- **Line**: 135
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:135](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Arguments**: `self`, `questions`, `user_input`, `response`, `_run_manager`

#### `_do_retrieval`

- **Type**: function
- **Description**: Function: _do_retrieval
- **Line**: 160
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:160](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Arguments**: `self`, `low_confidence_spans`, `_run_manager`, `user_input`, `response`, `initial_response`

#### `_extract_tokens_and_log_probs`

- **Type**: function
- **Description**: Extract tokens and log probabilities from chat model response.
- **Line**: 31
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:31](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Arguments**: `response`

#### `_low_confidence_spans`

- **Type**: function
- **Description**: Function: _low_confidence_spans
- **Line**: 58
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:58](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Arguments**: `tokens`, `log_probs`, `min_prob`, `min_token_gap`, `num_pad_tokens`

#### `from_llm`

- **Type**: function
- **Description**: Creates a FlareChain from a language model.

Args:
    llm: Language model to use.
    max_generation_len: Maximum length of the generated response.
    kwargs: Additional arguments to pass to the con
- **Line**: 250
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:250](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Arguments**: `cls`, `llm`, `max_generation_len`

#### `input_keys`

- **Type**: function
- **Description**: Input keys for the chain.
- **Line**: 126
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:126](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
- **Arguments**: `self`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Function: is_lc_serializable
- **Line**: 49
- **Reference**: [libs/langchain/langchain_classic/chains/flare/base.py:49](../libs/langchain/langchain_classic/chains/flare/base_docs.md)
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

#### `langchain_classic.chains.flare.prompts.FinishedOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.flare.prompts.FinishedOutputParser

#### `langchain_classic.chains.flare.prompts.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.flare.prompts.PROMPT

#### `langchain_classic.chains.flare.prompts.QUESTION_GENERATOR_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.flare.prompts.QUESTION_GENERATOR_PROMPT

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_openai.ChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.ChatOpenAI

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `math`

- **Type**: import
- **Description**: Imported module or function: math

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Active`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Augmented`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Enforce`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `FLARE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `FinishedOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Flare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Generated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Minimum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `NumPy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Preserve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Provided`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Questions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Retrieval`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/flare/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
