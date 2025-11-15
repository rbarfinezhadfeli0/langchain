# Keywords: libs/core/langchain_core/output_parsers/transform.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/transform.py`.

---

### Classs

#### `BaseCumulativeTransformOutputParser`

- **Type**: class
- **Description**: Base class for an output parser that can handle streaming input.
- **Line**: 99
- **Reference**: [libs/core/langchain_core/output_parsers/transform.py:99](../libs/core/langchain_core/output_parsers/transform_docs.md)
- **Methods**: `_diff`, `_transform`

#### `BaseTransformOutputParser`

- **Type**: class
- **Description**: Base class for an output parser that can handle streaming input.
- **Line**: 28
- **Reference**: [libs/core/langchain_core/output_parsers/transform.py:28](../libs/core/langchain_core/output_parsers/transform_docs.md)
- **Methods**: `_transform`, `transform`

### Functions

#### `_diff`

- **Type**: function
- **Description**: Convert parsed outputs into a diff format.

The semantics of this are up to the output parser.

Args:
    prev: The previous parsed output.
    next: The current parsed output.

Returns:
    The diff 
- **Line**: 107
- **Reference**: [libs/core/langchain_core/output_parsers/transform.py:107](../libs/core/langchain_core/output_parsers/transform_docs.md)
- **Arguments**: `self`, `prev`, `next`

#### `_transform`

- **Type**: function
- **Description**: Function: _transform
- **Line**: 126
- **Reference**: [libs/core/langchain_core/output_parsers/transform.py:126](../libs/core/langchain_core/output_parsers/transform_docs.md)
- **Arguments**: `self`, `input`

#### `transform`

- **Type**: function
- **Description**: Transform the input into the output format.

Args:
    input: The input to transform.
    config: The configuration to use for the transformation.
    **kwargs: Additional keyword arguments.

Yields:

- **Line**: 56
- **Reference**: [libs/core/langchain_core/output_parsers/transform.py:56](../libs/core/langchain_core/output_parsers/transform_docs.md)
- **Arguments**: `self`, `input`, `config`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.BaseMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessageChunk

#### `langchain_core.output_parsers.base.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.base.BaseOutputParser

#### `langchain_core.output_parsers.base.T`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.base.T

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.ChatGenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGenerationChunk

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.outputs.GenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.GenerationChunk

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `langchain_core.runnables.config.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.run_in_executor

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Transform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `_atransform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `_atransform_stream_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `_transform_stream_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `acc_gen`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `aparse_result`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `atransform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `chunk_gen`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `diff`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `diffs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/transform.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
