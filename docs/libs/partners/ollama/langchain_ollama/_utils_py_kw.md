# Keywords: libs/partners/ollama/langchain_ollama/_utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/ollama/langchain_ollama/_utils.py`.

---

### Functions

#### `merge_auth_headers`

- **Type**: function
- **Description**: Merge authentication headers into client kwargs in-place.

Args:
    client_kwargs: The client kwargs dict to update.
    auth_headers: Headers to merge (typically from `parse_url_with_auth`).
- **Line**: 101
- **Reference**: [libs/partners/ollama/langchain_ollama/_utils.py:101](../libs/partners/ollama/langchain_ollama/_utils_docs.md)
- **Arguments**: `client_kwargs`, `auth_headers`

#### `parse_url_with_auth`

- **Type**: function
- **Description**: Parse URL and extract `userinfo` credentials for headers.

Handles URLs of the form: `https://user:password@host:port/path`

Args:
    url: The URL to parse.

Returns:
    A tuple of `(cleaned_url, he
- **Line**: 50
- **Reference**: [libs/partners/ollama/langchain_ollama/_utils.py:50](../libs/partners/ollama/langchain_ollama/_utils_docs.md)
- **Arguments**: `url`

#### `validate_model`

- **Type**: function
- **Description**: Validate that a model exists in the local Ollama instance.

Args:
    client: The Ollama client.
    model_name: The name of the model to validate.

Raises:
    ValueError: If the model is not found o
- **Line**: 12
- **Reference**: [libs/partners/ollama/langchain_ollama/_utils.py:12](../libs/partners/ollama/langchain_ollama/_utils_docs.md)
- **Arguments**: `client`, `model_name`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

#### `httpx.ConnectError`

- **Type**: import
- **Description**: Imported module or function: httpx.ConnectError

#### `ollama.Client`

- **Type**: import
- **Description**: Imported module or function: ollama.Client

#### `ollama.ResponseError`

- **Type**: import
- **Description**: Imported module or function: ollama.ResponseError

#### `urllib.parse.unquote`

- **Type**: import
- **Description**: Imported module or function: urllib.parse.unquote

#### `urllib.parse.urlparse`

- **Type**: import
- **Description**: Imported module or function: urllib.parse.urlparse

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Authorization`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Basic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `ConnectError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Handles`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Headers`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Ollama`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `ResponseError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Strip`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `URLs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Utility`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `accessible`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `auth`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `auth_headers`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `authentication`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `b64encode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `cleaned_netloc`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `cleaned_url`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `client_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `connect`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `connection`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `credentials`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `decode`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `download`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `downloaded`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/langchain_ollama/_utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
