# Keywords: libs/core/langchain_core/language_models/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/language_models/base.py`.

---

### Classs

#### `BaseLanguageModel`

- **Type**: class
- **Description**: Abstract base class for interfacing with language models.

All language model wrappers inherited from `BaseLanguageModel`.
- **Line**: 115
- **Reference**: [libs/core/langchain_core/language_models/base.py:115](../libs/core/langchain_core/language_models/base_docs.md)
- **Methods**: `set_verbose`, `InputType`, `generate_prompt`, `with_structured_output`, `_identifying_params`, `get_token_ids`, `get_num_tokens`, `get_num_tokens_from_messages`

#### `LangSmithParams`

- **Type**: class
- **Description**: LangSmith parameters for tracing.
- **Line**: 48
- **Reference**: [libs/core/langchain_core/language_models/base.py:48](../libs/core/langchain_core/language_models/base_docs.md)
- **Methods**: 

### Functions

#### `InputType`

- **Type**: function
- **Description**: Get the input type for this `Runnable`.
- **Line**: 175
- **Reference**: [libs/core/langchain_core/language_models/base.py:175](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: `self`

#### `_get_token_ids_default_method`

- **Type**: function
- **Description**: Encode the text into token IDs.
- **Line**: 89
- **Reference**: [libs/core/langchain_core/language_models/base.py:89](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: `text`

#### `_get_verbosity`

- **Type**: function
- **Description**: Function: _get_verbosity
- **Line**: 111
- **Reference**: [libs/core/langchain_core/language_models/base.py:111](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: 

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 279
- **Reference**: [libs/core/langchain_core/language_models/base.py:279](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: `self`

#### `generate_prompt`

- **Type**: function
- **Description**: Pass a sequence of prompts to the model and return model generations.

This method should make use of batched calls for models that expose a batched
API.

Use this method when you want to:

1. Take ad
- **Line**: 183
- **Reference**: [libs/core/langchain_core/language_models/base.py:183](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `callbacks`

#### `get_num_tokens`

- **Type**: function
- **Description**: Get the number of tokens present in the text.

Useful for checking if an input fits in a model's context window.

This should be overridden by model-specific implementations to provide accurate
token 
- **Line**: 297
- **Reference**: [libs/core/langchain_core/language_models/base.py:297](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: `self`, `text`

#### `get_num_tokens_from_messages`

- **Type**: function
- **Description**: Get the number of tokens in the messages.

Useful for checking if an input fits in a model's context window.

This should be overridden by model-specific implementations to provide accurate
token coun
- **Line**: 314
- **Reference**: [libs/core/langchain_core/language_models/base.py:314](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: `self`, `messages`, `tools`

#### `get_token_ids`

- **Type**: function
- **Description**: Return the ordered IDs of the tokens in a text.

Args:
    text: The string input to tokenize.

Returns:
    A list of IDs corresponding to the tokens in the text, in order they occur
        in the t
- **Line**: 283
- **Reference**: [libs/core/langchain_core/language_models/base.py:283](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: `self`, `text`

#### `get_tokenizer`

- **Type**: function
- **Description**: Get a GPT-2 tokenizer instance.

This function is cached to avoid re-loading the tokenizer every time it is called.

Raises:
    ImportError: If the transformers package is not installed.

Returns:
  
- **Line**: 66
- **Reference**: [libs/core/langchain_core/language_models/base.py:66](../libs/core/langchain_core/language_models/base_docs.md)
- **Arguments**: 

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

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `functools.cache`

- **Type**: import
- **Description**: Imported module or function: functools.cache

#### `langchain_core.caches.BaseCache`

- **Type**: import
- **Description**: Imported module or function: langchain_core.caches.BaseCache

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.globals.get_verbose`

- **Type**: import
- **Description**: Imported module or function: langchain_core.globals.get_verbose

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `BaseCache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Cache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Caching`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `ChatPromptValueConcrete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Counting`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Encode`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `GPT2TokenizerFast`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Implement`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `LanguageModelLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `LanguageModelOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `LanguageModelOutputVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `MessageLikeRepresentation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Need`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Pass`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/language_models/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
