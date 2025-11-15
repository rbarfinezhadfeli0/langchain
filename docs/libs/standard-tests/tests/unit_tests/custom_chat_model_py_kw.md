# Keywords: libs/standard-tests/tests/unit_tests/custom_chat_model.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/tests/unit_tests/custom_chat_model.py`.

---

### Classs

#### `ChatParrotLink`

- **Type**: class
- **Description**: Chat Parrot Link.

A custom chat model that echoes the first `parrot_buffer_length` characters
of the input.

When contributing an implementation to LangChain, carefully document
the model including t
- **Line**: 18
- **Reference**: [libs/standard-tests/tests/unit_tests/custom_chat_model.py:18](../libs/standard-tests/tests/unit_tests/custom_chat_model_docs.md)
- **Methods**: `_generate`, `_stream`, `_llm_type`, `_identifying_params`

### Functions

#### `_generate`

- **Type**: function
- **Description**: Override the _generate method to implement the chat model logic.

This can be a call to an API, a call to a local model, or any other
implementation that generates a response to the input prompt.

Arg
- **Line**: 53
- **Reference**: [libs/standard-tests/tests/unit_tests/custom_chat_model.py:53](../libs/standard-tests/tests/unit_tests/custom_chat_model_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_identifying_params`

- **Type**: function
- **Description**: Return a dictionary of identifying parameters.

This information is used by the LangChain callback system, which
is used for tracing purposes make it possible to monitor LLMs.
- **Line**: 176
- **Reference**: [libs/standard-tests/tests/unit_tests/custom_chat_model.py:176](../libs/standard-tests/tests/unit_tests/custom_chat_model_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Get the type of language model used by this chat model.
- **Line**: 171
- **Reference**: [libs/standard-tests/tests/unit_tests/custom_chat_model.py:171](../libs/standard-tests/tests/unit_tests/custom_chat_model_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Stream the output of the model.

This method should be implemented if the model can generate output
in a streaming fashion. If the model does not support streaming,
do not implement it. In that case s
- **Line**: 105
- **Reference**: [libs/standard-tests/tests/unit_tests/custom_chat_model.py:105](../libs/standard-tests/tests/unit_tests/custom_chat_model_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.language_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.ai.UsageMetadata`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ai.UsageMetadata

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.ChatGenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGenerationChunk

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `INCLUDED`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Link`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Mark`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Parrot`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Replace`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `SHOULD`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Stream`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `UsageMetadata`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `Used`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `advanced`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `alias`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `applications`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `bird`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `brain`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/tests/unit_tests/custom_chat_model.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
