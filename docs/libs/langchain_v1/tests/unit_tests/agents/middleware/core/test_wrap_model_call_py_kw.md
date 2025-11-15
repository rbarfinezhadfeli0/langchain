# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py`.

---

### Classs

#### `AlwaysFailModel`

- **Type**: class
- **Description**: Class definition: AlwaysFailModel
- **Line**: 850
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:850](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `_generate`

#### `AlwaysFailingModel`

- **Type**: class
- **Description**: Model that always fails.
- **Line**: 180
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:180](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `AsyncFailOnceThenSucceed`

- **Type**: class
- **Description**: Class definition: AsyncFailOnceThenSucceed
- **Line**: 1097
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1097](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: 

#### `AsyncOnlyMiddleware`

- **Type**: class
- **Description**: Class definition: AsyncOnlyMiddleware
- **Line**: 1145
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1145](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: 

#### `CachingMiddleware`

- **Type**: class
- **Description**: Class definition: CachingMiddleware
- **Line**: 383
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:383](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `ClassMiddleware`

- **Type**: class
- **Description**: Class definition: ClassMiddleware
- **Line**: 986
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:986](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `CountingMiddleware`

- **Type**: class
- **Description**: Class definition: CountingMiddleware
- **Line**: 67
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:67](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

#### `CustomState`

- **Type**: class
- **Description**: Class definition: CustomState
- **Line**: 921
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:921](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: 

#### `ErrorRecoveryMiddleware`

- **Type**: class
- **Description**: Class definition: ErrorRecoveryMiddleware
- **Line**: 340
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:340](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `ErrorToSuccessMiddleware`

- **Type**: class
- **Description**: Class definition: ErrorToSuccessMiddleware
- **Line**: 299
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:299](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `FailFirstSucceedSecond`

- **Type**: class
- **Description**: Class definition: FailFirstSucceedSecond
- **Line**: 1242
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1242](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `_generate`

#### `FailOnceThenSucceed`

- **Type**: class
- **Description**: Class definition: FailOnceThenSucceed
- **Line**: 807
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:807](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `_generate`

#### `FailingModel`

- **Type**: class
- **Description**: Model that always fails.
- **Line**: 158
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:158](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `FirstMiddleware`

- **Type**: class
- **Description**: Class definition: FirstMiddleware
- **Line**: 564
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:564](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `InnerMiddleware`

- **Type**: class
- **Description**: Class definition: InnerMiddleware
- **Line**: 734
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:734](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `LimitedRetryMiddleware`

- **Type**: class
- **Description**: Middleware that limits its own retries.
- **Line**: 190
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:190](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

#### `LoggingMiddleware`

- **Type**: class
- **Description**: Class definition: LoggingMiddleware
- **Line**: 1078
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1078](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: 

#### `MaxRetriesMiddleware`

- **Type**: class
- **Description**: Class definition: MaxRetriesMiddleware
- **Line**: 127
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:127](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

#### `MiddleRetryMiddleware`

- **Type**: class
- **Description**: Class definition: MiddleRetryMiddleware
- **Line**: 724
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:724](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `MixedMiddleware`

- **Type**: class
- **Description**: Class definition: MixedMiddleware
- **Line**: 1167
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1167](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `before_model`, `wrap_model_call`

#### `MultiModelRetryMiddleware`

- **Type**: class
- **Description**: Class definition: MultiModelRetryMiddleware
- **Line**: 1231
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1231](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `MultiTransformMiddleware`

- **Type**: class
- **Description**: Class definition: MultiTransformMiddleware
- **Line**: 269
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:269](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `NoRetryMiddleware`

- **Type**: class
- **Description**: Class definition: NoRetryMiddleware
- **Line**: 168
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:168](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `OuterMiddleware`

- **Type**: class
- **Description**: Class definition: OuterMiddleware
- **Line**: 717
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:717](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `PassthroughMiddleware`

- **Type**: class
- **Description**: Class definition: PassthroughMiddleware
- **Line**: 33
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:33](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `PrefixMiddleware`

- **Type**: class
- **Description**: Class definition: PrefixMiddleware
- **Line**: 654
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:654](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `RequestModifyingMiddleware`

- **Type**: class
- **Description**: Class definition: RequestModifyingMiddleware
- **Line**: 1213
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1213](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `RetryMiddleware`

- **Type**: class
- **Description**: Class definition: RetryMiddleware
- **Line**: 1104
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1104](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: 

#### `RetryOnceMiddleware`

- **Type**: class
- **Description**: Class definition: RetryOnceMiddleware
- **Line**: 99
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:99](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

#### `SecondMiddleware`

- **Type**: class
- **Description**: Class definition: SecondMiddleware
- **Line**: 571
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:571](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `SelectiveErrorMiddleware`

- **Type**: class
- **Description**: Class definition: SelectiveErrorMiddleware
- **Line**: 322
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:322](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `SpecificErrorModel`

- **Type**: class
- **Description**: Class definition: SpecificErrorModel
- **Line**: 318
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:318](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `_generate`

#### `StateAwareMiddleware`

- **Type**: class
- **Description**: Class definition: StateAwareMiddleware
- **Line**: 476
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:476](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `StateTrackingRetryMiddleware`

- **Type**: class
- **Description**: Class definition: StateTrackingRetryMiddleware
- **Line**: 498
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:498](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `SuffixMiddleware`

- **Type**: class
- **Description**: Class definition: SuffixMiddleware
- **Line**: 661
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:661](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `SystemPromptMiddleware`

- **Type**: class
- **Description**: Class definition: SystemPromptMiddleware
- **Line**: 435
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:435](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

#### `TestAsyncWrapModelCall`

- **Type**: class
- **Description**: Test async execution with wrap_model_call.
- **Line**: 1071
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1071](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: 

#### `TestBasicWrapModelCall`

- **Type**: class
- **Description**: Test basic wrap_model_call functionality.
- **Line**: 27
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:27](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_passthrough_middleware`, `test_logging_middleware`, `test_counting_middleware`

#### `TestEdgeCases`

- **Type**: class
- **Description**: Test edge cases and error conditions.
- **Line**: 1206
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1206](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_middleware_modifies_request`, `test_multiple_yields_retry_different_models`

#### `TestErrorHandling`

- **Type**: class
- **Description**: Test error handling with wrap_model_call.
- **Line**: 289
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:289](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_convert_error_to_response`, `test_selective_error_handling`, `test_error_handling_with_success_path`

#### `TestMiddlewareComposition`

- **Type**: class
- **Description**: Test composition of multiple wrap_model_call middleware.
- **Line**: 526
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:526](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_two_middleware_composition`, `test_three_middleware_composition`, `test_retry_with_logging`, `test_multiple_transformations`, `test_retry_outer_transform_inner`, `test_middle_retry_middleware`

#### `TestRequestModification`

- **Type**: class
- **Description**: Test request modification with wrap_model_call.
- **Line**: 428
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:428](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_add_system_prompt`

#### `TestResponseRewriting`

- **Type**: class
- **Description**: Test response content rewriting with wrap_model_call.
- **Line**: 225
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:225](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_uppercase_response`, `test_prefix_response`, `test_multi_stage_transformation`

#### `TestRetryLogic`

- **Type**: class
- **Description**: Test retry logic with wrap_model_call.
- **Line**: 85
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:85](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_simple_retry_on_error`, `test_max_retries`, `test_no_retry_propagates_error`, `test_max_attempts_limit`

#### `TestShortCircuit`

- **Type**: class
- **Description**: Test short-circuit patterns with wrap_model_call.
- **Line**: 375
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:375](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_cache_short_circuit`

#### `TestStateAndRuntime`

- **Type**: class
- **Description**: Test state and runtime access in wrap_model_call.
- **Line**: 469
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:469](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_access_state_in_middleware`, `test_retry_with_state_tracking`

#### `TestSyncAsyncInterop`

- **Type**: class
- **Description**: Test sync/async interoperability.
- **Line**: 1139
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1139](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_sync_invoke_with_only_async_middleware_raises_error`, `test_sync_invoke_with_mixed_middleware`

#### `TestWrapModelCallDecorator`

- **Type**: class
- **Description**: Test the @wrap_model_call decorator for creating middleware.
- **Line**: 772
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:772](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `test_basic_decorator_usage`, `test_decorator_with_custom_name`, `test_decorator_retry_logic`, `test_decorator_response_rewriting`, `test_decorator_error_handling`, `test_decorator_with_state_access`, `test_multiple_decorated_middleware`, `test_decorator_with_custom_state_schema`, `test_decorator_with_tools_parameter`, `test_decorator_parentheses_optional`

#### `ThirdMiddleware`

- **Type**: class
- **Description**: Class definition: ThirdMiddleware
- **Line**: 578
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:578](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `wrap_model_call`

#### `TrackingModel`

- **Type**: class
- **Description**: Class definition: TrackingModel
- **Line**: 741
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:741](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Methods**: `_generate`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 436
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:436](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Arguments**: `self`, `system_prompt`

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 1243
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1243](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Arguments**: `self`, `messages`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 187
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:187](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Arguments**: `self`

#### `add_system_prompt`

- **Type**: function
- **Description**: Function: add_system_prompt
- **Line**: 1048
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1048](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Arguments**: `request`, `handler`

#### `before_model`

- **Type**: function
- **Description**: Function: before_model
- **Line**: 1168
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py:1168](../libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `ConnectionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Continue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `CustomMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Decorated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Fallback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Finally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Goodbye`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `HELLO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Inner`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Just`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Logging`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Middle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Modify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Network`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Outer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `PREFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Recovered`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Reply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `Retry`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py

#### `START`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_wrap_model_call.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
