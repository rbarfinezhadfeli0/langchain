# Keywords: libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py`.

---

### Classs

#### `AnswerWithSources`

- **Type**: class
- **Description**: An answer to the question, with sources.
- **Line**: 20
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py:20](../libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure_docs.md)
- **Methods**: 

### Functions

#### `create_qa_with_sources_chain`

- **Type**: function
- **Description**: Create a question answering chain that returns an answer with sources.

Args:
    llm: Language model to use for the chain.
    verbose: Whether to print the details of the chain
    **kwargs: Keyword
- **Line**: 122
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py:122](../libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure_docs.md)
- **Arguments**: `llm`, `verbose`

#### `create_qa_with_structure_chain`

- **Type**: function
- **Description**: Create a question answering chain with structure.

Create a question answering chain that returns an answer with sources
based on schema.

Args:
    llm: Language model to use for the chain.
    schem
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py:39](../libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure_docs.md)
- **Arguments**: `llm`, `schema`, `output_parser`, `prompt`, `verbose`

### Imports

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.openai_functions.utils.get_llm_kwargs`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.openai_functions.utils.get_llm_kwargs

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.output_parsers.BaseLLMOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseLLMOutputParser

#### `langchain_core.output_parsers.openai_functions.OutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.OutputFunctionsParser

#### `langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.prompts.chat.HumanMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.HumanMessagePromptTemplate

#### `langchain_core.utils.pydantic.is_basemodel_subclass`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.is_basemodel_subclass

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `BaseLLMOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `OutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `PydanticOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Refer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Tips`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `_output_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `algorithm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `asked`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/qa_with_structure.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
