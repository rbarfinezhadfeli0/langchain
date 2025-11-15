# Keywords: libs/core/langchain_core/prompts/structured.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/structured.py`.

---

### Classs

#### `StructuredPrompt`

- **Type**: class
- **Description**: Structured prompt template for a language model.
- **Line**: 28
- **Reference**: [libs/core/langchain_core/prompts/structured.py:28](../libs/core/langchain_core/prompts/structured_docs.md)
- **Methods**: `__init__`, `get_lc_namespace`, `from_messages_and_schema`, `__or__`, `pipe`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a structured prompt template.

Args:
    messages: sequence of messages.
    schema_: schema for the structured prompt.
    structured_output_kwargs: additional kwargs for structured output.
  
- **Line**: 35
- **Reference**: [libs/core/langchain_core/prompts/structured.py:35](../libs/core/langchain_core/prompts/structured_docs.md)
- **Arguments**: `self`, `messages`, `schema_`

#### `__or__`

- **Type**: function
- **Description**: Function: __or__
- **Line**: 128
- **Reference**: [libs/core/langchain_core/prompts/structured.py:128](../libs/core/langchain_core/prompts/structured_docs.md)
- **Arguments**: `self`, `other`

#### `from_messages_and_schema`

- **Type**: function
- **Description**: Create a chat prompt template from a variety of message formats.

Examples:
    Instantiation from a list of message templates:

    ```python
    from langchain_core.prompts import StructuredPrompt


- **Line**: 77
- **Reference**: [libs/core/langchain_core/prompts/structured.py:77](../libs/core/langchain_core/prompts/structured_docs.md)
- **Arguments**: `cls`, `messages`, `schema`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

For example, if the class is `langchain.llms.openai.OpenAI`, then the
namespace is `["langchain", "llms", "openai"]`

Returns:
    The namespace of the Lang
- **Line**: 65
- **Reference**: [libs/core/langchain_core/prompts/structured.py:65](../libs/core/langchain_core/prompts/structured_docs.md)
- **Arguments**: `cls`

#### `pipe`

- **Type**: function
- **Description**: Pipe the structured prompt to a language model.

Args:
    others: The language model to pipe the structured prompt to.
    name: The name of the pipeline.

Returns:
    A RunnableSequence object.

Ra
- **Line**: 138
- **Reference**: [libs/core/langchain_core/prompts/structured.py:138](../libs/core/langchain_core/prompts/structured_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core._api.beta_decorator.beta`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.beta_decorator.beta

#### `langchain_core.language_models.base.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.base.BaseLanguageModel

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.prompts.chat.MessageLikeRepresentation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.MessageLikeRepresentation

#### `langchain_core.prompts.string.PromptTemplateFormat`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.PromptTemplateFormat

#### `langchain_core.runnables.base.Other`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.Other

#### `langchain_core.runnables.base.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.Runnable

#### `langchain_core.runnables.base.RunnableSequence`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableSequence

#### `langchain_core.runnables.base.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableSerializable

#### `langchain_core.utils.get_pydantic_field_names`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.get_pydantic_field_names

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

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

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `BaseMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `ChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Instantiation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `MessageLikeRepresentation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Other`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `OutputSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Pipe`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `PromptTemplateFormat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `RunnableSequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `Structured`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `That`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `__module__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `beta`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `beta_decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/structured.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
