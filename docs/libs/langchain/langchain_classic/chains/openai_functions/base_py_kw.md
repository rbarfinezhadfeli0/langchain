# Keywords: libs/langchain/langchain_classic/chains/openai_functions/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/openai_functions/base.py`.

---

### Classs

#### `_OutputFormatter`

- **Type**: class
- **Description**: Output formatter.

Should always be used to format your response to the user.
- **Line**: 219
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/base.py:219](../libs/langchain/langchain_classic/chains/openai_functions/base_docs.md)
- **Methods**: 

### Functions

#### `create_openai_fn_chain`

- **Type**: function
- **Description**: [Legacy] Create an LLM chain that uses OpenAI functions.

Args:
    functions: A sequence of either dictionaries, pydantic.BaseModels classes, or
        Python functions. If dictionaries are passed i
- **Line**: 42
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/base.py:42](../libs/langchain/langchain_classic/chains/openai_functions/base_docs.md)
- **Arguments**: `functions`, `llm`, `prompt`

#### `create_structured_output_chain`

- **Type**: function
- **Description**: [Legacy] Create an LLMChain that uses an OpenAI function to get a structured output.

Args:
    output_schema: Either a dictionary or pydantic.BaseModel class. If a dictionary
        is passed in, it
- **Line**: 149
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/base.py:149](../libs/langchain/langchain_classic/chains/openai_functions/base_docs.md)
- **Arguments**: `output_schema`, `llm`, `prompt`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.LLMChain

#### `langchain_classic.chains.structured_output.base.create_openai_fn_runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.structured_output.base.create_openai_fn_runnable

#### `langchain_classic.chains.structured_output.base.create_structured_output_runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.structured_output.base.create_structured_output_runnable

#### `langchain_classic.chains.structured_output.base.get_openai_output_parser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.structured_output.base.get_openai_output_parser

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.BaseLLMOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseLLMOutputParser

#### `langchain_core.output_parsers.openai_functions.PydanticAttrOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.PydanticAttrOutputFunctionsParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.utils.function_calling.PYTHON_TO_JSON_TYPES`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.function_calling.PYTHON_TO_JSON_TYPES

#### `langchain_core.utils.function_calling.convert_to_openai_function`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.function_calling.convert_to_openai_function

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

### Identifiers

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Additionally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `BaseLLMOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `BaseModels`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Google`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Harry`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Identifying`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `JsonSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Legacy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Methods`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Need`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `OutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `PydanticAttrOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Record`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `RecordDog`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `RecordPerson`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `__call__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
