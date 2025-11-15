# Keywords: libs/langchain/langchain_classic/chains/openai_functions/extraction.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/openai_functions/extraction.py`.

---

### Classs

#### `PydanticSchema`

- **Type**: class
- **Description**: Class definition: PydanticSchema
- **Line**: 164
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/extraction.py:164](../libs/langchain/langchain_classic/chains/openai_functions/extraction_docs.md)
- **Methods**: 

### Functions

#### `_get_extraction_function`

- **Type**: function
- **Description**: Function: _get_extraction_function
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/extraction.py:21](../libs/langchain/langchain_classic/chains/openai_functions/extraction_docs.md)
- **Arguments**: `entity_schema`

#### `create_extraction_chain`

- **Type**: function
- **Description**: Creates a chain that extracts information from a passage.

Args:
    schema: The schema of the entities to extract.
    llm: The language model to use.
    prompt: The prompt to use for extraction.
  
- **Line**: 76
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/extraction.py:76](../libs/langchain/langchain_classic/chains/openai_functions/extraction_docs.md)
- **Arguments**: `schema`, `llm`, `prompt`, `tags`, `verbose`

#### `create_extraction_chain_pydantic`

- **Type**: function
- **Description**: Creates a chain that extracts information from a passage using Pydantic schema.

Args:
    pydantic_schema: The Pydantic schema of the entities to extract.
    llm: The language model to use.
    prom
- **Line**: 145
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/extraction.py:145](../libs/langchain/langchain_classic/chains/openai_functions/extraction_docs.md)
- **Arguments**: `pydantic_schema`, `llm`, `prompt`, `verbose`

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

#### `langchain_classic.chains.openai_functions.utils._resolve_schema_references`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.openai_functions.utils._resolve_schema_references

#### `langchain_classic.chains.openai_functions.utils.get_llm_kwargs`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.openai_functions.utils.get_llm_kwargs

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.openai_functions.JsonKeyOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.JsonKeyOutputFunctionsParser

#### `langchain_core.output_parsers.openai_functions.PydanticAttrOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.PydanticAttrOutputFunctionsParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.ChatPromptTemplate

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `ChatModels`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Extracts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Joke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `JsonKeyOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Passage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `PydanticAttrOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Tell`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `_convert_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `_resolve_schema_references`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `associate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `attr_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `capable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `cats`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/extraction.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
