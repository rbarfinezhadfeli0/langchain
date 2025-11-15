# Keywords: libs/core/langchain_core/prompts/few_shot.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/few_shot.py`.

---

### Classs

#### `FewShotChatMessagePromptTemplate`

- **Type**: class
- **Description**: Chat prompt template that supports few-shot examples.

The high level structure of produced by this prompt template is a list of messages
consisting of prefix message(s), example message(s), and suffi
- **Line**: 247
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:247](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Methods**: `is_lc_serializable`, `format_messages`, `format`, `pretty_repr`

#### `FewShotPromptTemplate`

- **Type**: class
- **Description**: Prompt template that contains few shot examples.
- **Line**: 115
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:115](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Methods**: `is_lc_serializable`, `__init__`, `template_is_valid`, `format`, `_prompt_type`, `save`

#### `_FewShotPromptTemplateMixin`

- **Type**: class
- **Description**: Prompt template that contains few shot examples.
- **Line**: 33
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:33](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Methods**: `check_examples_and_selector`, `_get_examples`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the few shot prompt template.
- **Line**: 141
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:141](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Arguments**: `self`

#### `_get_examples`

- **Type**: function
- **Description**: Get the examples to use for formatting the prompt.

Args:
    **kwargs: Keyword arguments to be passed to the example selector.

Returns:
    List of examples.

Raises:
    ValueError: If neither exam
- **Line**: 76
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:76](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Arguments**: `self`

#### `_prompt_type`

- **Type**: function
- **Description**: Return the prompt type key.
- **Line**: 228
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:228](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Arguments**: `self`

#### `check_examples_and_selector`

- **Type**: function
- **Description**: Check that one and only one of examples/example_selector are provided.

Args:
    values: The values to check.

Returns:
    The values if they are valid.

Raises:
    ValueError: If neither or both e
- **Line**: 51
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:51](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Arguments**: `cls`, `values`

#### `format`

- **Type**: function
- **Description**: Format the prompt with inputs generating a string.

Use this method to generate a string representation of a prompt consisting
of chat messages.

Useful for feeding into a string-based completion lang
- **Line**: 416
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:416](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Arguments**: `self`

#### `format_messages`

- **Type**: function
- **Description**: Format kwargs into a list of messages.

Args:
    **kwargs: keyword arguments to use for filling in templates in messages.

Returns:
    A list of formatted messages with all template variables filled
- **Line**: 374
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:374](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Arguments**: `self`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return False as this class is not serializable.
- **Line**: 365
- **Reference**: [libs/core/langchain_core/prompts/few_shot.py:365](../libs/core/langchain_core/prompts/few_shot_docs.md)
- **Arguments**: `cls`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.example_selectors.BaseExampleSelector`

- **Type**: import
- **Description**: Imported module or function: langchain_core.example_selectors.BaseExampleSelector

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `langchain_core.prompts.chat.BaseChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.BaseChatPromptTemplate

#### `langchain_core.prompts.message.BaseMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.message.BaseMessagePromptTemplate

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING

#### `langchain_core.prompts.string.StringPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.StringPromptTemplate

#### `langchain_core.prompts.string.check_valid_template`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.check_valid_template

#### `langchain_core.prompts.string.get_template_variables`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.get_template_variables

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

### Identifiers

#### `AIMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `BaseChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `BaseExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `BaseMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Chroma`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `ExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Saving`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `SemanticSimilarityExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `Show`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `StringPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `System`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
