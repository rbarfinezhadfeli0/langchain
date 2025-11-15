# Keywords: libs/core/langchain_core/outputs/llm_result.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/outputs/llm_result.py`.

---

### Classs

#### `LLMResult`

- **Type**: class
- **Description**: A container for results of an LLM call.

Both chat models and LLMs generate an LLMResult object. This object contains the
generated outputs and any additional information that the model provider wants
- **Line**: 15
- **Reference**: [libs/core/langchain_core/outputs/llm_result.py:15](../libs/core/langchain_core/outputs/llm_result_docs.md)
- **Methods**: `flatten`, `__eq__`

### Functions

#### `__eq__`

- **Type**: function
- **Description**: Check for `LLMResult` equality by ignoring any metadata related to runs.

Args:
    other: Another `LLMResult` object to compare against.

Returns:
    `True` if the generations and `llm_output` are e
- **Line**: 93
- **Reference**: [libs/core/langchain_core/outputs/llm_result.py:93](../libs/core/langchain_core/outputs/llm_result_docs.md)
- **Arguments**: `self`, `other`

#### `flatten`

- **Type**: function
- **Description**: Flatten generations into a single list.

Unpack list[list[Generation]] -> list[LLMResult] where each returned LLMResult
contains only a single Generation. If token usage information is available,
it i
- **Line**: 57
- **Reference**: [libs/core/langchain_core/outputs/llm_result.py:57](../libs/core/langchain_core/outputs/llm_result_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `copy.deepcopy`

- **Type**: import
- **Description**: Imported module or function: copy.deepcopy

#### `langchain_core.outputs.chat_generation.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.chat_generation.ChatGeneration

#### `langchain_core.outputs.chat_generation.ChatGenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.chat_generation.ChatGenerationChunk

#### `langchain_core.outputs.generation.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.generation.Generation

#### `langchain_core.outputs.generation.GenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.generation.GenerationChunk

#### `langchain_core.outputs.run_info.RunInfo`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.run_info.RunInfo

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Flatten`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Generated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `LLMResults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `NotImplemented`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `OpenAICallback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `RunInfo`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Unpack`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `Users`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `__hash__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `accessing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `assignment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `candidate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `chat_generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `choice`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `compare`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `completions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/outputs/llm_result.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
