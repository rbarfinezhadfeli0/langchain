# Keywords: libs/partners/openai/langchain_openai/chat_models/azure.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/langchain_openai/chat_models/azure.py`.

---

### Classs

#### `AzureChatOpenAI`

- **Type**: class
- **Description**: Azure OpenAI chat model integration.

Setup:
    Head to the Azure [OpenAI quickstart guide](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/chatgpt-quickstart?tabs=keyless%2Ctypescript-keyl
- **Line**: 34
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:34](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Methods**: `get_lc_namespace`, `lc_secrets`, `is_lc_serializable`, `validate_environment`, `_identifying_params`, `_llm_type`, `lc_attributes`, `_default_params`, `_get_ls_params`, `_create_chat_result`

### Functions

#### `_create_chat_result`

- **Type**: function
- **Description**: Function: _create_chat_result
- **Line**: 750
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:750](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `self`, `response`, `generation_info`

#### `_default_params`

- **Type**: function
- **Description**: Get the default parameters for calling Azure OpenAI API.
- **Line**: 725
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:725](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `self`

#### `_get_ls_params`

- **Type**: function
- **Description**: Get the parameters used to invoke the model.
- **Line**: 733
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:733](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `self`, `stop`

#### `_get_request_payload`

- **Type**: function
- **Description**: Get the request payload, using deployment name for Azure Responses API.
- **Line**: 789
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:789](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `self`, `input_`

#### `_identifying_params`

- **Type**: function
- **Description**: Get the identifying parameters.
- **Line**: 705
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:705](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `self`

#### `_is_pydantic_class`

- **Type**: function
- **Description**: Function: _is_pydantic_class
- **Line**: 30
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:30](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `obj`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 713
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:713](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `self`

#### `_stream`

- **Type**: function
- **Description**: Route to Chat Completions or Responses API.
- **Line**: 809
- **Reference**: [libs/partners/openai/langchain_openai/chat_models/azure.py:809](../libs/partners/openai/langchain_openai/chat_models/azure_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Active`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Angeles`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `AnswerWithJustification`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `AsyncAzureOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Azure`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `AzureOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `BaseChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Before`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Boston`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Completions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Directory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Distinct`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Enable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Francisco`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `French`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `GetPopulation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `GetWeather`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Head`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `However`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Image`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py

#### `Instantiate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/langchain_openai/chat_models/azure.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
