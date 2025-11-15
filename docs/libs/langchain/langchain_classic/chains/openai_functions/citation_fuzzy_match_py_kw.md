# Keywords: libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py`.

---

### Classs

#### `FactWithEvidence`

- **Type**: class
- **Description**: Class representing a single statement.

Each fact has a body and a list of sources.
If there are multiple facts make sure to break them apart
such that each one only uses a set of sources that are rel
- **Line**: 15
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py:15](../libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match_docs.md)
- **Methods**: `_get_span`, `get_spans`

#### `QuestionAnswer`

- **Type**: class
- **Description**: A question and its answer as a list of facts.

Each fact should have a source.
Each sentence contains a body and a list of sources.
- **Line**: 60
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py:60](../libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match_docs.md)
- **Methods**: 

### Functions

#### `_get_span`

- **Type**: function
- **Description**: Function: _get_span
- **Line**: 32
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py:32](../libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match_docs.md)
- **Arguments**: `self`, `quote`, `context`, `errs`

#### `create_citation_fuzzy_match_chain`

- **Type**: function
- **Description**: Create a citation fuzzy match chain.

Args:
    llm: Language model to use for the chain.

Returns:
    Chain (LLMChain) that can be used to answer questions with citations.
- **Line**: 128
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py:128](../libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match_docs.md)
- **Arguments**: `llm`

#### `create_citation_fuzzy_match_runnable`

- **Type**: function
- **Description**: Create a citation fuzzy match Runnable.

Example usage:

    ```python
    from langchain_classic.chains import create_citation_fuzzy_match_runnable
    from langchain_openai import ChatOpenAI

    mo
- **Line**: 77
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py:77](../libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match_docs.md)
- **Arguments**: `llm`

#### `get_spans`

- **Type**: function
- **Description**: Get spans of the substring quote in the context.

Args:
    context: The context in which to find the spans of the substring quote.

Returns:
    An iterator over the spans of the substring quote in t
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py:47](../libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match_docs.md)
- **Arguments**: `self`, `context`

### Imports

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.openai_functions.utils.get_llm_kwargs`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.openai_functions.utils.get_llm_kwargs

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseChatModel

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_functions.PydanticOutputFunctionsParser

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.prompts.chat.HumanMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.HumanMessagePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `regex`

- **Type**: import
- **Description**: Imported module or function: regex

### Identifiers

#### `Alice`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Body`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Charlie`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `PydanticOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `Tips`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `algorithm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `apart`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `asked`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `bind_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `blue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `body`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `brown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `citation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `citations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `cite`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/citation_fuzzy_match.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
