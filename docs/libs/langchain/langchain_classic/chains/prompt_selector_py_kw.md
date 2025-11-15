# Keywords: libs/langchain/langchain_classic/chains/prompt_selector.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/prompt_selector.py`.

---

### Classs

#### `BasePromptSelector`

- **Type**: class
- **Description**: Base class for prompt selectors.
- **Line**: 11
- **Reference**: [libs/langchain/langchain_classic/chains/prompt_selector.py:11](../libs/langchain/langchain_classic/chains/prompt_selector_docs.md)
- **Methods**: `get_prompt`

#### `ConditionalPromptSelector`

- **Type**: class
- **Description**: Prompt collection that goes through conditionals.
- **Line**: 19
- **Reference**: [libs/langchain/langchain_classic/chains/prompt_selector.py:19](../libs/langchain/langchain_classic/chains/prompt_selector_docs.md)
- **Methods**: `get_prompt`

### Functions

#### `get_prompt`

- **Type**: function
- **Description**: Get default prompt for a language model.

Args:
    llm: Language model to get prompt for.

Returns:
    Prompt to use for the language model.
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/chains/prompt_selector.py:29](../libs/langchain/langchain_classic/chains/prompt_selector_docs.md)
- **Arguments**: `self`, `llm`

#### `is_chat_model`

- **Type**: function
- **Description**: Check if the language model is a chat model.

Args:
    llm: Language model to check.

Returns:
    `True` if the language model is a BaseChatModel model, `False` otherwise.
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/chains/prompt_selector.py:56](../libs/langchain/langchain_classic/chains/prompt_selector_docs.md)
- **Arguments**: `llm`

#### `is_llm`

- **Type**: function
- **Description**: Check if the language model is a LLM.

Args:
    llm: Language model to check.

Returns:
    `True` if the language model is a BaseLLM model, `False` otherwise.
- **Line**: 44
- **Reference**: [libs/langchain/langchain_classic/chains/prompt_selector.py:44](../libs/langchain/langchain_classic/chains/prompt_selector_docs.md)
- **Arguments**: `llm`

### Imports

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.language_models.chat_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.BaseChatModel

#### `langchain_core.language_models.llms.BaseLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.BaseLLM

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `collection`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `condition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `conditionals`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `default_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `goes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `language_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `llms`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `match`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `prompts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `selectors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `that`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py

#### `through`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/prompt_selector.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
