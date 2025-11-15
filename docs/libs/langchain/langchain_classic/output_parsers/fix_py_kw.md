# Keywords: libs/langchain/langchain_classic/output_parsers/fix.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/output_parsers/fix.py`.

---

### Classs

#### `OutputFixingParser`

- **Type**: class
- **Description**: Wrap a parser and try to fix parsing errors.
- **Line**: 25
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:25](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Methods**: `is_lc_serializable`, `from_llm`, `parse`, `get_format_instructions`, `_type`, `OutputType`

#### `OutputFixingParserRetryChainInput`

- **Type**: class
- **Description**: Input for the retry chain of the OutputFixingParser.
- **Line**: 17
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:17](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Methods**: 

### Functions

#### `OutputType`

- **Type**: function
- **Description**: Function: OutputType
- **Line**: 155
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:155](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Arguments**: `self`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 150
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:150](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Create an OutputFixingParser from a language model and a parser.

Args:
    llm: llm to use for fixing
    parser: parser to use for parsing
    prompt: prompt to use for fixing
    max_retries: Maxim
- **Line**: 48
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:48](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Arguments**: `cls`, `llm`, `parser`, `prompt`, `max_retries`

#### `get_format_instructions`

- **Type**: function
- **Description**: Function: get_format_instructions
- **Line**: 146
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:146](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Arguments**: `self`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Function: is_lc_serializable
- **Line**: 30
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:30](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Arguments**: `cls`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/output_parsers/fix.py:70](../libs/langchain/langchain_classic/output_parsers/fix_docs.md)
- **Arguments**: `self`, `completion`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.output_parsers.prompts.NAIVE_FIX_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.prompts.NAIVE_FIX_PROMPT

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableSerializable

#### `pydantic.SkipValidation`

- **Type**: import
- **Description**: Imported module or function: pydantic.SkipValidation

#### `typing.Annotated`

- **Type**: import
- **Description**: Imported module or function: typing.Annotated

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing_extensions.TypedDict`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.TypedDict

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Legacy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `SkipValidation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `Wrap`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `aparse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `arun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `completion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `fixing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `hasattr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/fix.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
