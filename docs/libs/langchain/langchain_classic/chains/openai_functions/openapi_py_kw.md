# Keywords: libs/langchain/langchain_classic/chains/openai_functions/openapi.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/openai_functions/openapi.py`.

---

### Classs

#### `SimpleRequestChain`

- **Type**: class
- **Description**: Chain for making a simple request to an API endpoint.
- **Line**: 201
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/openapi.py:201](../libs/langchain/langchain_classic/chains/openai_functions/openapi_docs.md)
- **Methods**: `input_keys`, `output_keys`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Run the logic of this chain and return the output.
- **Line**: 221
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/openapi.py:221](../libs/langchain/langchain_classic/chains/openai_functions/openapi_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_format_url`

- **Type**: function
- **Description**: Function: _format_url
- **Line**: 31
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/openapi.py:31](../libs/langchain/langchain_classic/chains/openai_functions/openapi_docs.md)
- **Arguments**: `url`, `path_params`

#### `_openapi_params_to_json_schema`

- **Type**: function
- **Description**: Function: _openapi_params_to_json_schema
- **Line**: 69
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/openapi.py:69](../libs/langchain/langchain_classic/chains/openai_functions/openapi_docs.md)
- **Arguments**: `params`, `spec`

#### `default_call_api`

- **Type**: function
- **Description**: Function: default_call_api
- **Line**: 171
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/openapi.py:171](../libs/langchain/langchain_classic/chains/openai_functions/openapi_docs.md)
- **Arguments**: `name`, `fn_args`, `headers`, `params`, `timeout`

#### `get_openapi_chain`

- **Type**: function
- **Description**: Create a chain for querying an API from a OpenAPI spec.

Note: this class is deprecated. See below for a replacement implementation.
    The benefits of this implementation are:

    - Uses LLM tool c
- **Line**: 261
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/openapi.py:261](../libs/langchain/langchain_classic/chains/openai_functions/openapi_docs.md)
- **Arguments**: `spec`, `llm`, `prompt`, `request_chain`, `llm_chain_kwargs`, `verbose`, `headers`, `params`

#### `input_keys`

- **Type**: function
- **Description**: Function: input_keys
- **Line**: 213
- **Reference**: [libs/langchain/langchain_classic/chains/openai_functions/openapi.py:213](../libs/langchain/langchain_classic/chains/openai_functions/openapi_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.defaultdict`

- **Type**: import
- **Description**: Imported module or function: collections.defaultdict

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.sequential.SequentialChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.sequential.SequentialChain

#### `langchain_community.tools.APIOperation`

- **Type**: import
- **Description**: Imported module or function: langchain_community.tools.APIOperation

#### `langchain_community.utilities.openapi.OpenAPISpec`

- **Type**: import
- **Description**: Imported module or function: langchain_community.utilities.openapi.OpenAPISpec

### Identifiers

#### `APIOperation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `BLE001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Calling`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Includes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `JSONPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `JsonOutputFunctionsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Limit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `MIME`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Main`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Method`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `OpenAPI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `OpenAPISpec`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Parameter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Request`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `SequentialChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `Support`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/openai_functions/openapi.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
