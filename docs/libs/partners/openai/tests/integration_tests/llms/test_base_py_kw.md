# Keywords: libs/partners/openai/tests/integration_tests/llms/test_base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/integration_tests/llms/test_base.py`.

---

### Functions

#### `mock_completion`

- **Type**: function
- **Description**: Function: mock_completion
- **Line**: 262
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:262](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_batch`

- **Type**: function
- **Description**: Test batch tokens from OpenAI.
- **Line**: 49
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:49](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_invoke`

- **Type**: function
- **Description**: Test invoke tokens from OpenAI.
- **Line**: 66
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:66](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_batch`

- **Type**: function
- **Description**: Test streaming tokens from OpenAI.
- **Line**: 144
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:144](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_call`

- **Type**: function
- **Description**: Test valid call to openai.
- **Line**: 75
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:75](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_invoke`

- **Type**: function
- **Description**: Test streaming tokens from OpenAI.
- **Line**: 163
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:163](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_llm_output_contains_model_name`

- **Type**: function
- **Description**: Test llm_output contains model_name.
- **Line**: 82
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:82](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_modelname_to_contextsize_invalid`

- **Type**: function
- **Description**: Test model name to context size on an invalid model.
- **Line**: 255
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:255](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_modelname_to_contextsize_valid`

- **Type**: function
- **Description**: Test model name to context size on a valid model.
- **Line**: 250
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:250](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_multiple_prompts`

- **Type**: function
- **Description**: Test completion with multiple prompts.
- **Line**: 172
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:172](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_stop_valid`

- **Type**: function
- **Description**: Test openai stop logic on valid configuration.
- **Line**: 90
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:90](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_streaming`

- **Type**: function
- **Description**: Test streaming tokens from OpenAI.
- **Line**: 102
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:102](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_streaming_best_of_error`

- **Type**: function
- **Description**: Test validation for streaming fails if best_of is not 1.
- **Line**: 181
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:181](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_streaming_call`

- **Type**: function
- **Description**: Test valid call to openai.
- **Line**: 200
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:200](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_streaming_callback`

- **Type**: function
- **Description**: Test that streaming correctly invokes on_llm_new_token callback.
- **Line**: 207
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:207](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_streaming_multiple_prompts_error`

- **Type**: function
- **Description**: Test validation for streaming fails if multiple prompts are given.
- **Line**: 193
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:193](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_openai_streaming_n_error`

- **Type**: function
- **Description**: Test validation for streaming fails if n is not 1.
- **Line**: 187
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:187](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
- **Arguments**: 

#### `test_stream`

- **Type**: function
- **Description**: Test streaming tokens from OpenAI.
- **Line**: 13
- **Reference**: [libs/partners/openai/tests/integration_tests/llms/test_base.py:13](../libs/partners/openai/tests/integration_tests/llms/test_base_docs.md)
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

#### `langchain_openai.OpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.OpenAI

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.fake.callbacks.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.fake.callbacks.FakeCallbackHandler

### Identifiers

#### `Because`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `Pickle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `Rick`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `Write`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `anything`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `best_of`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `callback_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `callback_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `choices`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `cmpl`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `completion`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `completion_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `created`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `davinci`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `fails`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `finish_reason`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `first_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `first_output`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `five`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py

#### `fixture`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/integration_tests/llms/test_base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
