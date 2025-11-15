# Keywords: libs/langchain_v1/langchain/embeddings/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/embeddings/base.py`.

---

### Functions

#### `_check_pkg`

- **Type**: function
- **Description**: Check if a package is installed.
- **Line**: 116
- **Reference**: [libs/langchain_v1/langchain/embeddings/base.py:116](../libs/langchain_v1/langchain/embeddings/base_docs.md)
- **Arguments**: `pkg`

#### `_get_provider_list`

- **Type**: function
- **Description**: Get formatted list of providers and their packages.
- **Line**: 21
- **Reference**: [libs/langchain_v1/langchain/embeddings/base.py:21](../libs/langchain_v1/langchain/embeddings/base_docs.md)
- **Arguments**: 

#### `_infer_model_and_provider`

- **Type**: function
- **Description**: Function: _infer_model_and_provider
- **Line**: 81
- **Reference**: [libs/langchain_v1/langchain/embeddings/base.py:81](../libs/langchain_v1/langchain/embeddings/base_docs.md)
- **Arguments**: `model`

#### `_parse_model_string`

- **Type**: function
- **Description**: Parse a model string into provider and model name components.

The model string should be in the format 'provider:model-name', where provider
is one of the supported providers.

Args:
    model_name: 
- **Line**: 26
- **Reference**: [libs/langchain_v1/langchain/embeddings/base.py:26](../libs/langchain_v1/langchain/embeddings/base_docs.md)
- **Arguments**: `model_name`

#### `init_embeddings`

- **Type**: function
- **Description**: Initialize an embedding model from a model name and optional provider.

!!! note
    Requires the integration package for the chosen model provider to be installed.

    See the `model_provider` param
- **Line**: 123
- **Reference**: [libs/langchain_v1/langchain/embeddings/base.py:123](../libs/langchain_v1/langchain/embeddings/base_docs.md)
- **Arguments**: `model`

### Imports

#### `functools`

- **Type**: import
- **Description**: Imported module or function: functools

#### `importlib.util`

- **Type**: import
- **Description**: Imported module or function: importlib.util

#### `langchain_aws.BedrockEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_aws.BedrockEmbeddings

#### `langchain_cohere.CohereEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_cohere.CohereEmbeddings

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_google_vertexai.VertexAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_google_vertexai.VertexAIEmbeddings

#### `langchain_huggingface.HuggingFaceEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.HuggingFaceEmbeddings

#### `langchain_mistralai.MistralAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_mistralai.MistralAIEmbeddings

#### `langchain_ollama.OllamaEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_ollama.OllamaEmbeddings

#### `langchain_openai.AzureOpenAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.AzureOpenAIEmbeddings

#### `langchain_openai.OpenAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.OpenAIEmbeddings

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `AzureOpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `BedrockEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `CohereEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Goodbye`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `HuggingFaceEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `MistralAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `OllamaEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Provider`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Refer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Requires`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Supported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `Using`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `VertexAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `With`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `above`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `added`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `amazon`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `azure_openai`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `bedrock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/embeddings/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
