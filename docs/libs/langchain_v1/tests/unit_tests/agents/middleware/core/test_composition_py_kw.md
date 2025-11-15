# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py`.

---

### Classs

#### `TestChainModelCallHandlers`

- **Type**: class
- **Description**: Test the `_chain_model_call_handlers` composition function.
- **Line**: 39
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:39](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Methods**: `test_empty_handlers_returns_none`, `test_single_handler_returns_unchanged`, `test_two_handlers_basic_composition`, `test_three_handlers_composition`, `test_inner_handler_retry`, `test_error_to_success_conversion`, `test_request_modification`, `test_composition_preserves_state_and_runtime`, `test_multiple_yields_in_retry_loop`

### Functions

#### `create_mock_base_handler`

- **Type**: function
- **Description**: Helper to create a base handler that returns `ModelResponse`.
- **Line**: 30
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:30](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `content`

#### `create_test_request`

- **Type**: function
- **Description**: Helper to create a `ModelRequest` with sensible defaults.
- **Line**: 13
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:13](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: 

#### `first`

- **Type**: function
- **Description**: Function: first
- **Line**: 93
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:93](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `handler`

- **Type**: function
- **Description**: Function: handler
- **Line**: 50
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:50](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `base_handler`

#### `inner`

- **Type**: function
- **Description**: Function: inner
- **Line**: 221
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:221](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `inner_passthrough`

- **Type**: function
- **Description**: Function: inner_passthrough
- **Line**: 172
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:172](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `inner_retries`

- **Type**: function
- **Description**: Function: inner_retries
- **Line**: 252
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:252](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `inner_track_request`

- **Type**: function
- **Description**: Function: inner_track_request
- **Line**: 198
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:198](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `inner_with_retry`

- **Type**: function
- **Description**: Function: inner_with_retry
- **Line**: 135
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:135](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `mock_base_handler`

- **Type**: function
- **Description**: Function: mock_base_handler
- **Line**: 264
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:264](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `req`

#### `outer`

- **Type**: function
- **Description**: Function: outer
- **Line**: 216
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:216](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `outer_add_context`

- **Type**: function
- **Description**: Function: outer_add_context
- **Line**: 192
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:192](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `outer_counts_calls`

- **Type**: function
- **Description**: Function: outer_counts_calls
- **Line**: 248
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:248](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `outer_error_handler`

- **Type**: function
- **Description**: Function: outer_error_handler
- **Line**: 165
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:165](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `outer_passthrough`

- **Type**: function
- **Description**: Function: outer_passthrough
- **Line**: 132
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:132](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `second`

- **Type**: function
- **Description**: Function: second
- **Line**: 99
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:99](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

#### `test_composition_preserves_state_and_runtime`

- **Type**: function
- **Description**: Test that state and runtime are passed through composition.
- **Line**: 211
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:211](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_empty_handlers_returns_none`

- **Type**: function
- **Description**: Test that empty handlers list returns None.
- **Line**: 42
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:42](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_error_to_success_conversion`

- **Type**: function
- **Description**: Test handler converting error to success response.
- **Line**: 162
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:162](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_inner_handler_retry`

- **Type**: function
- **Description**: Test inner handler retrying before outer sees response.
- **Line**: 128
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:128](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_multiple_yields_in_retry_loop`

- **Type**: function
- **Description**: Test handler that retries multiple times.
- **Line**: 244
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:244](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_request_modification`

- **Type**: function
- **Description**: Test handlers modifying the request.
- **Line**: 188
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:188](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_single_handler_returns_unchanged`

- **Type**: function
- **Description**: Test that single handler is wrapped to normalize output.
- **Line**: 47
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:47](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_three_handlers_composition`

- **Type**: function
- **Description**: Test composition of three handlers.
- **Line**: 89
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:89](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `test_two_handlers_basic_composition`

- **Type**: function
- **Description**: Test basic composition of two handlers.
- **Line**: 58
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:58](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `self`

#### `third`

- **Type**: function
- **Description**: Function: third
- **Line**: 105
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py:105](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition_docs.md)
- **Arguments**: `request`, `handler`

### Imports

#### `langchain.agents.factory._chain_model_call_handlers`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.factory._chain_model_call_handlers

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langgraph.runtime.Runtime`

- **Type**: import
- **Description**: Imported module or function: langgraph.runtime.Runtime

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Fallback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Helper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Outer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Retry`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Runtime`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `_chain_model_call_handlers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `base_handler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `call_count`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `composed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `composition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `converted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `converting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `execution_order`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `fail`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

#### `failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
