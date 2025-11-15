# Keywords: libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py`.

---

### Classs

#### `FinalStreamingStdOutCallbackHandler`

- **Type**: class
- **Description**: Callback handler for streaming in agents.

Only works with agents using LLMs that support streaming.

Only the final output of the agent will be streamed.
- **Line**: 12
- **Reference**: [libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py:12](../libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only_docs.md)
- **Methods**: `append_to_last_tokens`, `check_if_answer_reached`, `__init__`, `on_llm_start`, `on_llm_new_token`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Instantiate FinalStreamingStdOutCallbackHandler.

Args:
    answer_prefix_tokens: Token sequence that prefixes the answer.
        Default is ["Final", "Answer", ":"]
    strip_tokens: Ignore white sp
- **Line**: 34
- **Reference**: [libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py:34](../libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only_docs.md)
- **Arguments**: `self`

#### `append_to_last_tokens`

- **Type**: function
- **Description**: Append token to the last tokens.
- **Line**: 20
- **Reference**: [libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py:20](../libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only_docs.md)
- **Arguments**: `self`, `token`

#### `check_if_answer_reached`

- **Type**: function
- **Description**: Check if the answer has been reached.
- **Line**: 28
- **Reference**: [libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py:28](../libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Run on new LLM token. Only available when streaming is enabled.
- **Line**: 79
- **Reference**: [libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py:79](../libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only_docs.md)
- **Arguments**: `self`, `token`

#### `on_llm_start`

- **Type**: function
- **Description**: Run when LLM starts running.
- **Line**: 69
- **Reference**: [libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py:69](../libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only_docs.md)
- **Arguments**: `self`, `serialized`, `prompts`

### Imports

#### `langchain_core.callbacks.StreamingStdOutCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.StreamingStdOutCallbackHandler

#### `sys`

- **Type**: import
- **Description**: Imported module or function: sys

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Handler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Remember`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `StreamingStdOutCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `Token`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `answer_prefix_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `answer_prefix_tokens_stripped`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `answer_reached`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `comparing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `determine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `enabled`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `flush`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `itself`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `last`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `last_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `last_tokens_stripped`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `lines`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/callbacks/streaming_stdout_final_only.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
