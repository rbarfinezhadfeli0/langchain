# Keywords: libs/core/langchain_core/prompts/loading.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/loading.py`.

---

### Functions

#### `_load_chat_prompt`

- **Type**: function
- **Description**: Load chat prompt from config.
- **Line**: 180
- **Reference**: [libs/core/langchain_core/prompts/loading.py:180](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `config`

#### `_load_examples`

- **Type**: function
- **Description**: Load examples if necessary.
- **Line**: 64
- **Reference**: [libs/core/langchain_core/prompts/loading.py:64](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `config`

#### `_load_few_shot_prompt`

- **Type**: function
- **Description**: Load the "few shot" prompt from the config.
- **Line**: 95
- **Reference**: [libs/core/langchain_core/prompts/loading.py:95](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `config`

#### `_load_output_parser`

- **Type**: function
- **Description**: Load output parser.
- **Line**: 85
- **Reference**: [libs/core/langchain_core/prompts/loading.py:85](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `config`

#### `_load_prompt`

- **Type**: function
- **Description**: Load the prompt template from config.
- **Line**: 117
- **Reference**: [libs/core/langchain_core/prompts/loading.py:117](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `config`

#### `_load_prompt_from_file`

- **Type**: function
- **Description**: Load prompt from file.
- **Line**: 160
- **Reference**: [libs/core/langchain_core/prompts/loading.py:160](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `file`, `encoding`

#### `_load_template`

- **Type**: function
- **Description**: Load template from the path if applicable.
- **Line**: 44
- **Reference**: [libs/core/langchain_core/prompts/loading.py:44](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `var_name`, `config`

#### `load_prompt`

- **Type**: function
- **Description**: Unified method for loading a prompt from LangChainHub or local fs.

Args:
    path: Path to the prompt file.
    encoding: Encoding of the file.

Returns:
    A PromptTemplate object.

Raises:
    Run
- **Line**: 137
- **Reference**: [libs/core/langchain_core/prompts/loading.py:137](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `path`, `encoding`

#### `load_prompt_from_config`

- **Type**: function
- **Description**: Load prompt from Config Dict.

Args:
    config: Dict containing the prompt configuration.

Returns:
    A PromptTemplate object.

Raises:
    ValueError: If the prompt type is not supported.
- **Line**: 20
- **Reference**: [libs/core/langchain_core/prompts/loading.py:20](../libs/core/langchain_core/prompts/loading_docs.md)
- **Arguments**: `config`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.output_parsers.string.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.string.StrOutputParser

#### `langchain_core.prompts.base.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.base.BasePromptTemplate

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.prompts.few_shot.FewShotPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.few_shot.FewShotPromptTemplate

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `yaml`

- **Type**: import
- **Description**: Imported module or function: yaml

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Disabled`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Encoding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `FewShotPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Lang`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `LangChainHub`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Loading`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Unified`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `_path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `_type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `applicable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `config_type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/loading.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
