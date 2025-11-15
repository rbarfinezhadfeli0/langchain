# Keywords: libs/langchain/langchain_classic/chains/api/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/api/base.py`.

---

### Classs

#### `APIChain`

- **Type**: class
- **Description**: Raise an ImportError if APIChain is used without langchain_community.
- **Line**: 390
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:390](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Methods**: `__init__`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Raise an ImportError if APIChain is used without langchain_community.
- **Line**: 393
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:393](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Arguments**: `self`

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 277
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:277](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 385
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:385](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Arguments**: `self`

#### `_check_in_allowed_domain`

- **Type**: function
- **Description**: Check if a URL is in the allowed domains.

Args:
    url: The input URL.
    limit_to_domains: The allowed domains.

Returns:
    `True` if the URL is in the allowed domains, `False` otherwise.
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:37](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Arguments**: `url`, `limit_to_domains`

#### `_extract_scheme_and_domain`

- **Type**: function
- **Description**: Extract the scheme + domain from a given URL.

Args:
    url: The input URL.

Returns:
    A 2-tuple of scheme and domain
- **Line**: 24
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:24](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Arguments**: `url`

#### `from_llm_and_api_docs`

- **Type**: function
- **Description**: Load chain from just an LLM and the api docs.
- **Line**: 361
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:361](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Arguments**: `cls`, `llm`, `api_docs`, `headers`, `api_url_prompt`, `api_response_prompt`, `limit_to_domains`

#### `input_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 225
- **Reference**: [libs/langchain/langchain_classic/chains/api/base.py:225](../libs/langchain/langchain_classic/chains/api/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `ChainState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Control`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `DELETE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Easier`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Exercise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `JSONPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Limit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `NOTE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `OpenAPI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `PATCH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `POST`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `RequestsToolkit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Security`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `StateGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Subset`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `Support`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `TextRequestsWrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `There`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/api/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
