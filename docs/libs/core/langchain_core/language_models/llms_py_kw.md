# Keywords: libs/core/langchain_core/language_models/llms.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/language_models/llms.py`.

---

### Classs

#### `BaseLLM`

- **Type**: class
- **Description**: Base LLM abstract interface.

It should take in a prompt and return a string.
- **Line**: 290
- **Reference**: [libs/core/langchain_core/language_models/llms.py:290](../libs/core/langchain_core/language_models/llms_docs.md)
- **Methods**: `_serialized`, `OutputType`, `_convert_input`, `_get_ls_params`, `invoke`, `batch`, `stream`, `_generate`, `_stream`, `generate_prompt`

#### `LLM`

- **Type**: class
- **Description**: Simple interface for implementing a custom LLM.

You should subclass this class and implement the following:

- `_call` method: Run the LLM on the given prompt and input (used by `invoke`).
- `_identi
- **Line**: 1396
- **Reference**: [libs/core/langchain_core/language_models/llms.py:1396](../libs/core/langchain_core/language_models/llms_docs.md)
- **Methods**: `_call`, `_generate`

### Functions

#### `OutputType`

- **Type**: function
- **Description**: Get the input type for this `Runnable`.
- **Line**: 308
- **Reference**: [libs/core/langchain_core/language_models/llms.py:308](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`

#### `__str__`

- **Type**: function
- **Description**: Return a string representation of the object for printing.
- **Line**: 1345
- **Reference**: [libs/core/langchain_core/language_models/llms.py:1345](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`

#### `_before_sleep`

- **Type**: function
- **Description**: Function: _before_sleep
- **Line**: 91
- **Reference**: [libs/core/langchain_core/language_models/llms.py:91](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `retry_state`

#### `_call`

- **Type**: function
- **Description**: Run the LLM on the given input.

Override this method to implement the LLM logic.

Args:
    prompt: The prompt to generate from.
    stop: Stop words to use when generating.

        Model output is 
- **Line**: 1422
- **Reference**: [libs/core/langchain_core/language_models/llms.py:1422](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_convert_input`

- **Type**: function
- **Description**: Function: _convert_input
- **Line**: 312
- **Reference**: [libs/core/langchain_core/language_models/llms.py:312](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`, `model_input`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 1488
- **Reference**: [libs/core/langchain_core/language_models/llms.py:1488](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `run_manager`

#### `_generate_helper`

- **Type**: function
- **Description**: Function: _generate_helper
- **Line**: 799
- **Reference**: [libs/core/langchain_core/language_models/llms.py:799](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `run_managers`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get standard params for tracing.
- **Line**: 325
- **Reference**: [libs/core/langchain_core/language_models/llms.py:325](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`, `stop`

#### `_get_run_ids_list`

- **Type**: function
- **Description**: Function: _get_run_ids_list
- **Line**: 1052
- **Reference**: [libs/core/langchain_core/language_models/llms.py:1052](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `run_id`, `prompts`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 1352
- **Reference**: [libs/core/langchain_core/language_models/llms.py:1352](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`

#### `_log_error_once`

- **Type**: function
- **Description**: Log an error once.
- **Line**: 66
- **Reference**: [libs/core/langchain_core/language_models/llms.py:66](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `msg`

#### `_resolve_cache`

- **Type**: function
- **Description**: Resolve the cache.
- **Line**: 129
- **Reference**: [libs/core/langchain_core/language_models/llms.py:129](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: 

#### `_serialized`

- **Type**: function
- **Description**: Function: _serialized
- **Line**: 301
- **Reference**: [libs/core/langchain_core/language_models/llms.py:301](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Stream the LLM on the given prompt.

This method should be overridden by subclasses that support streaming.

If not implemented, the default behavior of calls to stream will be to
fallback to the non-
- **Line**: 697
- **Reference**: [libs/core/langchain_core/language_models/llms.py:697](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `batch`

- **Type**: function
- **Description**: Function: batch
- **Line**: 410
- **Reference**: [libs/core/langchain_core/language_models/llms.py:410](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `self`, `inputs`, `config`

#### `create_base_retry_decorator`

- **Type**: function
- **Description**: Create a retry decorator for a given LLM and provided a list of error types.

Args:
    error_types: List of error types to retry on.
    max_retries: Number of retries.
    run_manager: Callback mana
- **Line**: 71
- **Reference**: [libs/core/langchain_core/language_models/llms.py:71](../libs/core/langchain_core/language_models/llms_docs.md)
- **Arguments**: `error_types`, `max_retries`, `run_manager`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `Arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Argument`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `BaseCache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `BaseMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Cache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `ChatPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Generations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Identifying`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `LangSmithParams`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Need`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/llms.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
