# Keywords: libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py`.

---

### Classs

#### `HuggingFaceEndpoint`

- **Type**: class
- **Description**: Hugging Face Endpoint. This works with any model that supports text generation (i.e. text completion) task.

To use this class, you should have installed the `huggingface_hub` package, and
the environ
- **Line**: 29
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:29](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Methods**: `build_extra`, `validate_environment`, `_default_params`, `_identifying_params`, `_llm_type`, `_invocation_params`, `_call`, `_stream`

### Functions

#### `_call`

- **Type**: function
- **Description**: Call out to HuggingFace Hub's inference endpoint.
- **Line**: 324
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:324](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling text generation inference API.
- **Line**: 283
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:283](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Arguments**: `self`

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 302
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:302](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Arguments**: `self`

#### `_invocation_params`

- **Type**: function
- **Description**: Function: _invocation_params
- **Line**: 317
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:317](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Arguments**: `self`, `runtime_stop`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 313
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:313](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Function: _stream
- **Line**: 384
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:384](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `build_extra`

- **Type**: function
- **Description**: Build extra kwargs from additional params that were passed in.
- **Line**: 169
- **Reference**: [libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py:169](../libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint_docs.md)
- **Arguments**: `cls`, `values`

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

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `huggingface_hub.AsyncInferenceClient`

- **Type**: import
- **Description**: Imported module or function: huggingface_hub.AsyncInferenceClient

#### `huggingface_hub.InferenceClient`

- **Type**: import
- **Description**: Imported module or function: huggingface_hub.InferenceClient

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

#### `langchain_core.callbacks.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

### Identifiers

#### `Activate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `AsyncInferenceClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Basic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Decoding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Deep`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Endpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Face`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Holds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Hugging`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `HuggingFace`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Inference`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `InferenceClient`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Large`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Learning`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Maybe`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Mistral`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Natural`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Nemo`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Novita`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Random`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Repo`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/llms/huggingface_endpoint.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
