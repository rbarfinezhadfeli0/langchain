# Keywords: libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py`.

---

### Classs

#### `AnthropicPromptCachingMiddleware`

- **Type**: class
- **Description**: Prompt Caching Middleware.

Optimizes API usage by caching conversation prefixes for Anthropic models.

Requires both 'langchain' and 'langchain-anthropic' packages to be installed.

Learn more about 
- **Line**: 30
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py:30](../libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching_docs.md)
- **Methods**: `__init__`, `_should_apply_caching`, `_apply_cache_control`, `wrap_model_call`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the middleware with cache control settings.

Args:
    type: The type of cache to use, only "ephemeral" is supported.
    ttl: The time to live for the cache, only "5m" and "1h" are
       
- **Line**: 41
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py:41](../libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching_docs.md)
- **Arguments**: `self`, `type`, `ttl`, `min_messages_to_cache`, `unsupported_model_behavior`

#### `_apply_cache_control`

- **Type**: function
- **Description**: Apply cache control settings to the request.

Args:
    request: The model request to modify.
- **Line**: 97
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py:97](../libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching_docs.md)
- **Arguments**: `self`, `request`

#### `_should_apply_caching`

- **Type**: function
- **Description**: Check if caching should be applied to the request.

Args:
    request: The model request to check.

Returns:
    True if caching should be applied, False otherwise.

Raises:
    ValueError: If model i
- **Line**: 67
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py:67](../libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching_docs.md)
- **Arguments**: `self`, `request`

#### `wrap_model_call`

- **Type**: function
- **Description**: Modify the model request to add cache control blocks.

Args:
    request: The model request to potentially modify.
    handler: The handler to execute the model request.

Returns:
    The model respon
- **Line**: 105
- **Reference**: [libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py:105](../libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching_docs.md)
- **Arguments**: `self`, `request`, `handler`

### Imports

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.ModelCallResult`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelCallResult

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain_anthropic.chat_models.ChatAnthropic`

- **Type**: import
- **Description**: Imported module or function: langchain_anthropic.chat_models.ChatAnthropic

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `warnings.warn`

- **Type**: import
- **Description**: Imported module or function: warnings.warn

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Caching`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Learn`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `ModelCallResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Modify`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Optimizes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Requires`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `applied`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `awrap_model_call`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `build`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `cache`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `cache_control`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `caching`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/langchain_anthropic/middleware/prompt_caching.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
