# Keywords: libs/partners/openai/tests/integration_tests/llms/test_azure.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/integration_tests/llms/test_azure.py`.

---

### Functions

#### `_get_llm`

- **Type**: function
- **Description**: Function: _get_llm
- **Line**: 23
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:23](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: 

#### `llm`

- **Type**: function
- **Description**: Function: llm
- **Line**: 34
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:34](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: 

#### `test_openai_batch`

- **Type**: function
- **Description**: Test streaming tokens from AzureOpenAI.
- **Line**: 84
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:84](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_call`

- **Type**: function
- **Description**: Test valid call to openai.
- **Line**: 39
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:39](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_invoke`

- **Type**: function
- **Description**: Test streaming tokens from AzureOpenAI.
- **Line**: 99
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:99](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_multiple_prompts`

- **Type**: function
- **Description**: Test completion with multiple prompts.
- **Line**: 106
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:106](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_streaming`

- **Type**: function
- **Description**: Test streaming tokens from AzureOpenAI.
- **Line**: 46
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:46](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: `llm`

#### `test_openai_streaming_best_of_error`

- **Type**: function
- **Description**: Test validation for streaming fails if best_of is not 1.
- **Line**: 114
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:114](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: 

#### `test_openai_streaming_call`

- **Type**: function
- **Description**: Test valid call to openai.
- **Line**: 133
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:133](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: 

#### `test_openai_streaming_callback`

- **Type**: function
- **Description**: Test that streaming correctly invokes on_llm_new_token callback.
- **Line**: 140
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:140](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: 

#### `test_openai_streaming_multiple_prompts_error`

- **Type**: function
- **Description**: Test validation for streaming fails if multiple prompts are given.
- **Line**: 126
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:126](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: 

#### `test_openai_streaming_n_error`

- **Type**: function
- **Description**: Test validation for streaming fails if n is not 1.
- **Line**: 120
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_azure.py:120](../libs/partners/openai/tests/integration_tests/llms/test_azure_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `langchain_core.callbacks.CallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManager

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_openai.AzureOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.AzureOpenAI

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.fake.callbacks.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.fake.callbacks.FakeCallbackHandler

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AzureOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `Pickle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `Rick`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `Write`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `azure_endpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `best_of`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `callback_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `callback_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `completion`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `deployment_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `environ`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `fails`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `fixture`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `full_response`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `generate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `generation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `generations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `generator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `invokes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_azure.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
