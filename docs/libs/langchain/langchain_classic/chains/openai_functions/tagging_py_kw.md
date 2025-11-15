# Keywords: libs/langchain/langchain_classic/chains/openai_functions/tagging.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/openai_functions/tagging.py`.

---

### Functions

#### `_get_tagging_function`

- **Type**: function
- **Description**: Function: _get_tagging_function
- **Line**: 19
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/tagging.py:19](../libs/langchain/langchain_classic/chains/openai_functions/tagging_docs.md)
- **Arguments**: `schema`

#### `create_tagging_chain`

- **Type**: function
- **Description**: Create tagging chain from schema.

Create a chain that extracts information from a passage
based on a schema.

This function is deprecated. Please use `with_structured_output` instead.
See example usa
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/tagging.py:51](../libs/langchain/langchain_classic/chains/openai_functions/tagging_docs.md)
- **Arguments**: `schema`, `llm`, `prompt`

#### `create_tagging_chain_pydantic`

- **Type**: function
- **Description**: Create tagging chain from Pydantic schema.

Create a chain that extracts information from a passage
based on a Pydantic schema.

This function is deprecated. Please use `with_structured_output` instea
- **Line**: 127
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/tagging.py:127](../libs/langchain/langchain_classic/chains/openai_functions/tagging_docs.md)
- **Arguments**: `pydantic_schema`, `llm`, `prompt`

### Imports

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.openai_functions.utils._convert_schema`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.openai_functions.utils._convert_schema

#### `langchain_classic.chains.openai_functions.utils.get_llm_kwargs`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.openai_functions.utils.get_llm_kwargs

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.openai_functions.JsonOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.JsonOutputFunctionsParser

#### `langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser

#### `langchain_core.prompts.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.ChatPromptTemplate

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `ChatModels`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Extracts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Joke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `JsonOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Passage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `PydanticOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Read`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `Tagged`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `_convert_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `capable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `claude`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `cross`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `date`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `desired`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/tagging.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
