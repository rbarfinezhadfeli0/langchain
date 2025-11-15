# Keywords: libs/langchain/langchain_classic/chains/structured_output/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/structured_output/base.py`.

---

### Classs

#### `_OutputFormatter`

- **Type**: class
- **Description**: Output formatter.

Should always be used to format your response to the user.
- **Line**: 568
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:568](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Methods**: 

### Functions

#### `_create_openai_functions_structured_output_runnable`

- **Type**: function
- **Description**: Function: _create_openai_functions_structured_output_runnable
- **Line**: 549
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:549](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Arguments**: `output_schema`, `llm`, `prompt`

#### `_create_openai_json_runnable`

- **Type**: function
- **Description**: Function: _create_openai_json_runnable
- **Line**: 524
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:524](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Arguments**: `output_schema`, `llm`, `prompt`

#### `_create_openai_tools_runnable`

- **Type**: function
- **Description**: Function: _create_openai_tools_runnable
- **Line**: 450
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:450](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Arguments**: `tool`, `llm`

#### `_get_openai_tool_output_parser`

- **Type**: function
- **Description**: Function: _get_openai_tool_output_parser
- **Line**: 475
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:475](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Arguments**: `tool`

#### `create_openai_fn_runnable`

- **Type**: function
- **Description**: Create a runnable sequence that uses OpenAI functions.

Args:
    functions: A sequence of either dictionaries, pydantic.BaseModels classes, or
        Python functions. If dictionaries are passed in,
- **Line**: 66
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:66](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Arguments**: `functions`, `llm`, `prompt`

#### `create_structured_output_runnable`

- **Type**: function
- **Description**: Create a runnable for extracting structured outputs.

Args:
    output_schema: Either a dictionary or pydantic.BaseModel class. If a dictionary
        is passed in, it's assumed to already be a valid
- **Line**: 185
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:185](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Arguments**: `output_schema`, `llm`, `prompt`

#### `get_openai_output_parser`

- **Type**: function
- **Description**: Get the appropriate function output parser given the user functions.

Args:
    functions: Sequence where element is a dictionary, a pydantic.BaseModel class,
        or a Python function. If a dictio
- **Line**: 493
- **Reference**: [libs/langchain/langchain_classic/chains/structured_output/base.py:493](../libs/langchain/langchain_classic/chains/structured_output/base_docs.md)
- **Arguments**: `functions`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Additionally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `BaseGenerationOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `BaseLLMOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `BaseModels`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `ChatModels`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Google`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Harry`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Identifying`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Joke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `JsonOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `JsonOutputKeyToolsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `JsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `JsonSchema`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Need`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `OutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Protect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/structured_output/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
