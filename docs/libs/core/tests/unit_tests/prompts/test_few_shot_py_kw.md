# Keywords: libs/core/tests/unit_tests/prompts/test_few_shot.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/prompts/test_few_shot.py`.

---

### Classs

#### `AsIsSelector`

- **Type**: class
- **Description**: An example selector for testing purposes.

This selector returns the examples as-is.
- **Line**: 373
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:373](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Methods**: `__init__`, `add_example`, `select_examples`

#### `AsyncAsIsSelector`

- **Type**: class
- **Description**: An example selector for testing purposes.

This selector returns the examples as-is.
- **Line**: 469
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:469](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Methods**: `__init__`, `add_example`, `select_examples`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initializes the selector.
- **Line**: 475
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:475](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: `self`, `examples`

#### `add_example`

- **Type**: function
- **Description**: Function: add_example
- **Line**: 479
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:479](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: `self`, `example`

#### `example_jinja2_prompt`

- **Type**: function
- **Description**: Function: example_jinja2_prompt
- **Line**: 30
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:30](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `select_examples`

- **Type**: function
- **Description**: Function: select_examples
- **Line**: 482
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:482](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: `self`, `input_variables`

#### `test_auto_infer_input_variables`

- **Type**: function
- **Description**: Test prompt works with just a suffix.
- **Line**: 63
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:63](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_few_shot_chat_message_prompt_template_infer_input_variables`

- **Type**: function
- **Description**: Check that it can infer input variables if not provided.
- **Line**: 445
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:445](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_few_shot_chat_message_prompt_template_with_selector`

- **Type**: function
- **Description**: Tests for few shot chat message template with an example selector.
- **Line**: 409
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:409](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_few_shot_prompt_template_with_selector`

- **Type**: function
- **Description**: Tests for few shot chat message template with an example selector.
- **Line**: 391
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:391](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_partial`

- **Type**: function
- **Description**: Test prompt can be partialed.
- **Line**: 201
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:201](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_partial_init_func`

- **Type**: function
- **Description**: Test prompt can be initialized with partial variables.
- **Line**: 174
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:174](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_partial_init_string`

- **Type**: function
- **Description**: Test prompt can be initialized with partial variables.
- **Line**: 147
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:147](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_prompt_jinja2_extra_input_variables`

- **Type**: function
- **Description**: Test error is raised when there are too many input variables.
- **Line**: 307
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:307](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: `example_jinja2_prompt`

#### `test_prompt_jinja2_functionality`

- **Type**: function
- **Description**: Function: test_prompt_jinja2_functionality
- **Line**: 237
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:237](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: `example_jinja2_prompt`

#### `test_prompt_jinja2_missing_input_variables`

- **Type**: function
- **Description**: Test error is raised when input variables are not provided.
- **Line**: 260
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:260](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: `example_jinja2_prompt`

#### `test_prompt_missing_input_variables`

- **Type**: function
- **Description**: Test error is raised when input variables are not provided.
- **Line**: 74
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:74](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

#### `test_suffix_only`

- **Type**: function
- **Description**: Test prompt works with just a suffix.
- **Line**: 48
- **Reference**: [libs/core/tests/unit_tests/prompts/test_few_shot.py:48](../libs/core/tests/unit_tests/prompts/test_few_shot_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.example_selectors.BaseExampleSelector`

- **Type**: import
- **Description**: Imported module or function: langchain_core.example_selectors.BaseExampleSelector

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.prompts.AIMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.AIMessagePromptTemplate

#### `langchain_core.prompts.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.ChatPromptTemplate

#### `langchain_core.prompts.HumanMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.HumanMessagePromptTemplate

#### `langchain_core.prompts.chat.SystemMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.SystemMessagePromptTemplate

#### `langchain_core.prompts.few_shot.FewShotChatMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.few_shot.FewShotChatMessagePromptTemplate

#### `langchain_core.prompts.few_shot.FewShotPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.few_shot.FewShotPromptTemplate

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `AIMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `BaseExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Ending`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `FewShotChatMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `FewShotPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Initializes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Starting`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `SystemMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `They`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `UserWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `aformat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `aformat_messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `animals`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `antonym`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `aselect_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py

#### `escape`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/prompts/test_few_shot.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
