# Keywords: libs/core/langchain_core/rate_limiters.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/rate_limiters.py`.

---

### Classs

#### `BaseRateLimiter`

- **Type**: class
- **Description**: Base class for rate limiters.

Usage of the base limiter is through the acquire and aacquire methods depending
on whether running in a sync or async context.

Implementations are free to add a timeout
- **Line**: 11
- **Reference**: [libs/core/langchain_core/rate_limiters.py:11](../libs/core/langchain_core/rate_limiters_docs.md)
- **Methods**: `acquire`

#### `InMemoryRateLimiter`

- **Type**: class
- **Description**: An in memory rate limiter based on a token bucket algorithm.

This is an in memory rate limiter, so it cannot rate limit across
different processes.

The rate limiter only allows time-based rate limit
- **Line**: 67
- **Reference**: [libs/core/langchain_core/rate_limiters.py:67](../libs/core/langchain_core/rate_limiters_docs.md)
- **Methods**: `__init__`, `_consume`, `acquire`

### Functions

#### `__init__`

- **Type**: function
- **Description**: A rate limiter based on a token bucket.

These tokens have nothing to do with LLM tokens. They are just
a way to keep track of how many requests can be made at a given time.

This rate limiter is desi
- **Line**: 120
- **Reference**: [libs/core/langchain_core/rate_limiters.py:120](../libs/core/langchain_core/rate_limiters_docs.md)
- **Arguments**: `self`

#### `_consume`

- **Type**: function
- **Description**: Try to consume a token.

Returns:
    True means that the tokens were consumed, and the caller can proceed to
    make the request. A False means that the tokens were not consumed, and
    the caller 
- **Line**: 160
- **Reference**: [libs/core/langchain_core/rate_limiters.py:160](../libs/core/langchain_core/rate_limiters_docs.md)
- **Arguments**: `self`

#### `acquire`

- **Type**: function
- **Description**: Attempt to acquire a token from the rate limiter.

This method blocks until the required tokens are available if `blocking`
is set to `True`.

If `blocking` is set to `False`, the method will immediat
- **Line**: 192
- **Reference**: [libs/core/langchain_core/rate_limiters.py:192](../libs/core/langchain_core/rate_limiters_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc`

- **Type**: import
- **Description**: Imported module or function: abc

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

### Identifiers

#### `ASYNC110`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Controls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Event`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Implementations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Rate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `There`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `They`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Usage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Used`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `Wake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `_consume_lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `aacquire`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `account`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `acquired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `acquiring`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `actor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `algorithm`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `astral`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/rate_limiters.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
