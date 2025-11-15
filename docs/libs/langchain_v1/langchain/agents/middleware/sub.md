# Subtree Keyword Index: libs/langchain_v1/langchain/agents/middleware

## Scope

This keyword index covers all files under `libs/langchain_v1/langchain/agents/middleware` and its subdirectories.

## Keywords

Total keywords in this subtree: 447

### Keyword List

| Keyword | Files |
|---------|-------|
| `.context_editing` | `__init__.py` |
| `.file_search` | `__init__.py` |
| `.human_in_the_loop` | `__init__.py` |
| `.model_call_limit` | `__init__.py` |
| `.model_fallback` | `__init__.py` |
| `.pii` | `__init__.py` |
| `.shell_tool` | `__init__.py` |
| `.summarization` | `__init__.py` |
| `.todo` | `__init__.py` |
| `.tool_call_limit` | `__init__.py` |
| `.tool_emulator` | `__init__.py` |
| `.tool_retry` | `__init__.py` |
| `.tool_selection` | `__init__.py` |
| `.types` | `__init__.py` |
| `__call__` | `types.py`, `types.py`, `types.py`, `types.py`, `human_in_the_loop.py` |
| `__future__` | `model_fallback.py`, `file_search.py`, `types.py`, `tool_call_limit.py`, `_redaction.py` *(9 more)* |
| `__init__` | `summarization.py`, `model_fallback.py`, `file_search.py`, `tool_call_limit.py`, `tool_call_limit.py` *(12 more)* |
| `__post_init__` | `_execution.py`, `_execution.py`, `_execution.py`, `shell_tool.py` |
| `_acreate_summary` | `summarization.py` |
| `_apply_hash_strategy` | `_redaction.py` |
| `_apply_mask_strategy` | `_redaction.py` |
| `_apply_post_spawn_limits` | `_execution.py` |
| `_apply_redact_strategy` | `_redaction.py` |
| `_apply_redactions` | `shell_tool.py` |
| `_build_cleared_tool_input_message` | `context_editing.py` |
| `_build_command` | `_execution.py`, `_execution.py` |
| `_build_final_ai_message_content` | `tool_call_limit.py` |
| `_build_limit_exceeded_message` | `model_call_limit.py` |
| `_build_new_messages` | `summarization.py` |
| `_build_tool_message_content` | `tool_call_limit.py` |
| `_calculate_delay` | `tool_retry.py` |
| `_CallableReturningModelResponse` | `types.py` |
| `_CallableReturningPromptString` | `types.py` |
| `_CallableReturningToolResponse` | `types.py` |
| `_CallableWithStateAndRuntime` | `types.py` |
| `_can_use_prlimit` | `_execution.py` |
| `_cleanup_resources` | `shell_tool.py` |
| `_collect_output` | `shell_tool.py` |
| `_configure` | `_execution.py` |
| `_create_action_and_config` | `human_in_the_loop.py` |
| `_create_preexec_fn` | `_execution.py` |
| `_create_resources` | `shell_tool.py` |
| `_create_summary` | `summarization.py` |
| `_create_tool_selection_response` | `tool_selection.py` |
| `_cutoff_separates_tool_pair` | `summarization.py` |
| `_DescriptionFactory` | `human_in_the_loop.py` |
| `_determine_cutoff_index` | `summarization.py` |
| `_determine_platform` | `_execution.py` |
| `_drain_queue` | `shell_tool.py` |
| `_enqueue_stream` | `shell_tool.py` |
| `_ensure_message_ids` | `summarization.py` |
| `_expand` | `file_search.py` |
| `_expand_include_patterns` | `file_search.py` |
| `_extract_tool_call_ids` | `summarization.py` |
| `_find_safe_cutoff` | `summarization.py` |
| `_find_token_based_cutoff` | `summarization.py` |
| `_format_failure_message` | `tool_retry.py` |
| `_format_grep_results` | `file_search.py` |
| `_format_override` | `_execution.py` |
| `_format_tool_message` | `shell_tool.py` |
| `_get_or_create_resources` | `shell_tool.py` |
| `_get_profile_limits` | `summarization.py` |
| `_handle_failure` | `tool_retry.py` |
| `_has_tool_calls` | `summarization.py` |
| `_InputAgentState` | `types.py` |
| `_is_safe_cutoff_point` | `summarization.py` |
| `_is_valid_include_pattern` | `file_search.py` |
| `_kill_process` | `shell_tool.py` |
| `_launch_subprocess` | `_execution.py` |
| `_match_include_pattern` | `file_search.py` |
| `_matches_tool_filter` | `tool_call_limit.py` |
| `_ModelRequestOverrides` | `types.py` |
| `_normalize_commands` | `shell_tool.py` |
| `_normalize_env` | `shell_tool.py` |
| `_normalize_shell_command` | `shell_tool.py` |
| `_OutputAgentState` | `types.py` |
| `_partition_messages` | `summarization.py` |
| `_passes_luhn` | `_redaction.py` |
| `_prepare_selection_request` | `tool_selection.py` |
| `_process_content` | `pii.py` |
| `_process_decision` | `human_in_the_loop.py` |
| `_process_selection_response` | `tool_selection.py` |
| `_python_search` | `file_search.py` |
| `_render_tool_list` | `tool_selection.py` |
| `_resolve_binary` | `_execution.py`, `_execution.py` |
| `_ripgrep_search` | `file_search.py` |
| `_run_shell_tool` | `shell_tool.py` |
| `_run_shutdown_commands` | `shell_tool.py` |
| `_run_startup_commands` | `shell_tool.py` |
| `_safe_int` | `shell_tool.py` |
| `_separate_tool_calls` | `tool_call_limit.py` |
| `_ShellToolInput` | `shell_tool.py` |
| `_should_mount_workspace` | `_execution.py` |
| `_should_retry_exception` | `tool_retry.py` |
| `_should_retry_tool` | `tool_retry.py` |
| `_should_summarize` | `summarization.py` |
| `_trim_messages_for_summary` | `summarization.py` |
| `_validate_and_resolve_path` | `file_search.py` |
| `_validate_context_size` | `summarization.py` |
| `_would_exceed_limit` | `tool_call_limit.py` |
| `a` | `types.py`, `types.py` |
| `aafter_agent` | `types.py`, `shell_tool.py` |
| `aafter_model` | `types.py`, `tool_call_limit.py`, `human_in_the_loop.py`, `pii.py`, `model_call_limit.py` |
| `abc` | `_execution.py` |
| `ABC` | `_execution.py` |
| `abefore_agent` | `types.py`, `shell_tool.py` |
| `abefore_model` | `summarization.py`, `types.py`, `pii.py`, `model_call_limit.py` |
| `Action` | `human_in_the_loop.py` |
| `ActionRequest` | `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` *(4 more)* |
| `add_messages` | `types.py` |
| `after_agent` | `types.py`, `types.py`, `types.py`, `types.py`, `shell_tool.py` |
| `after_model` | `types.py`, `types.py`, `types.py`, `types.py`, `tool_call_limit.py` *(3 more)* |
| `AfterAgentMiddleware` | `types.py`, `types.py` |
| `AfterModelMiddleware` | `types.py`, `types.py` |
| `AgentMiddleware` | `summarization.py`, `summarization.py`, `summarization.py`, `__init__.py`, `__init__.py` *(113 more)* |
| `AgentState` | `summarization.py`, `summarization.py`, `summarization.py`, `__init__.py`, `__init__.py` *(60 more)* |
| `AIMessage` | `tool_call_limit.py`, `human_in_the_loop.py`, `pii.py`, `model_call_limit.py` |
| `ALL` | `tool_emulator.py` |
| `an` | `summarization.py` |
| `annotations` | `model_fallback.py`, `file_search.py`, `types.py`, `tool_call_limit.py`, `_redaction.py` *(9 more)* |
| `Any` | `summarization.py`, `human_in_the_loop.py` |
| `AnyMessage` | `summarization.py`, `summarization.py`, `summarization.py`, `summarization.py`, `summarization.py` *(22 more)* |
| `AppArmor` | `_execution.py` |
| `apply` | `_redaction.py`, `context_editing.py`, `context_editing.py` |
| `apply_strategy` | `_redaction.py` |
| `ApproveDecision` | `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` |
| `ARG001` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(10 more)* |
| `ARG002` | `summarization.py`, `summarization.py`, `tool_call_limit.py`, `shell_tool.py`, `shell_tool.py` *(4 more)* |
| `AssertionError` | `tool_selection.py`, `tool_selection.py`, `tool_selection.py`, `tool_selection.py` |
| `async_retry` | `types.py` |
| `async_wrapped` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(2 more)* |
| `async_wrapped_from_sync` | `types.py` |
| `asyncio` | `tool_retry.py` |
| `AttributeError` | `summarization.py` |
| `Awaitable` | `model_fallback.py`, `types.py`, `types.py`, `todo.py`, `tool_selection.py` *(3 more)* |
| `awrap_model_call` | `model_fallback.py`, `types.py`, `types.py`, `todo.py`, `tool_selection.py` *(1 more)* |
| `awrap_tool_call` | `types.py`, `types.py`, `types.py`, `tool_retry.py`, `tool_emulator.py` |
| `BaseChatModel` | `summarization.py`, `summarization.py`, `summarization.py`, `model_fallback.py`, `model_fallback.py` *(20 more)* |
| `BaseException` | `shell_tool.py`, `shell_tool.py` |
| `BaseExecutionPolicy` | `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py` *(4 more)* |
| `BaseMessage` | `types.py`, `types.py`, `context_editing.py`, `context_editing.py`, `context_editing.py` *(3 more)* |
| `BaseModel` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py` |
| `BaseTool` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(39 more)* |
| `BEFORE` | `todo.py` |
| `before_agent` | `types.py`, `types.py`, `types.py`, `types.py`, `shell_tool.py` |
| `before_model` | `summarization.py`, `types.py`, `types.py`, `types.py`, `types.py` *(3 more)* |
| `BeforeAgentMiddleware` | `types.py`, `types.py` |
| `BeforeModelMiddleware` | `types.py`, `types.py` |
| `BLE001` | `summarization.py`, `summarization.py`, `summarization.py`, `model_fallback.py`, `model_fallback.py` *(4 more)* |
| `BrokenPipeError` | `shell_tool.py` |
| `BUILTIN_DETECTORS` | `_redaction.py`, `_redaction.py`, `_redaction.py`, `_redaction.py` |
| `Callable` | `summarization.py`, `_redaction.py`, `pii.py` |
| `CalledProcessError` | `file_search.py` |
| `class` | `types.py`, `types.py`, `types.py`, `_execution.py`, `_execution.py` *(4 more)* |
| `clearing.` | `context_editing.py` |
| `ClearToolUsesEdit` | `__init__.py`, `__init__.py`, `context_editing.py`, `context_editing.py`, `context_editing.py` *(3 more)* |
| `CLI` | `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py` *(4 more)* |
| `CodexSandboxExecutionPolicy` | `__init__.py`, `__init__.py`, `_execution.py`, `_execution.py`, `_execution.py` *(3 more)* |
| `collections.abc` | `summarization.py`, `model_fallback.py`, `types.py`, `types.py`, `_redaction.py` *(9 more)* |
| `Command` | `types.py`, `todo.py`, `tool_retry.py`, `tool_emulator.py` |
| `command` | `shell_tool.py` |
| `CommandExecutionResult` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` *(1 more)* |
| `conditional_before_agent` | `types.py` |
| `conditional_before_model` | `types.py` |
| `conditional_middleware` | `types.py` |
| `context_aware_prompt` | `types.py` |
| `ContextEdit` | `context_editing.py`, `context_editing.py`, `context_editing.py`, `context_editing.py`, `context_editing.py` |
| `ContextEditingMiddleware` | `__init__.py`, `__init__.py`, `context_editing.py`, `context_editing.py`, `context_editing.py` |
| `ContextFraction` | `summarization.py`, `summarization.py` |
| `contextlib` | `file_search.py`, `shell_tool.py` |
| `ContextMessages` | `summarization.py`, `summarization.py` |
| `ContextSize` | `summarization.py`, `summarization.py`, `summarization.py`, `summarization.py`, `summarization.py` *(6 more)* |
| `ContextT` | `types.py`, `tool_call_limit.py` |
| `ContextTokens` | `summarization.py`, `summarization.py` |
| `count_tokens` | `context_editing.py`, `context_editing.py`, `context_editing.py`, `context_editing.py` |
| `count_tokens_approximately` | `summarization.py`, `context_editing.py` |
| `CPU` | `_execution.py`, `_execution.py` |
| `create_agent` | `model_fallback.py`, `file_search.py`, `tool_call_limit.py`, `todo.py`, `pii.py` *(2 more)* |
| `custom_after_agent` | `types.py` |
| `custom_after_model` | `types.py` |
| `custom_before_agent` | `types.py` |
| `custom_before_model` | `types.py` |
| `dataclass` | `types.py`, `_redaction.py`, `_execution.py`, `tool_selection.py`, `shell_tool.py` *(1 more)* |
| `dataclasses` | `types.py`, `_redaction.py`, `_execution.py`, `tool_selection.py`, `shell_tool.py` *(1 more)* |
| `datetime` | `file_search.py`, `file_search.py` |
| `DecisionType` | `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` |
| `decorator` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(5 more)* |
| `DEFAULT_SUMMARY_PROMPT` | `summarization.py`, `summarization.py` |
| `DEFAULT_SYSTEM_PROMPT` | `tool_selection.py`, `tool_selection.py` |
| `DEFAULT_TOOL_DESCRIPTION` | `shell_tool.py`, `shell_tool.py` |
| `DEFAULT_TOOL_PLACEHOLDER` | `context_editing.py`, `context_editing.py` |
| `DeprecationWarning` | `summarization.py`, `summarization.py` |
| `detect_credit_card` | `_redaction.py` |
| `detect_email` | `_redaction.py` |
| `detect_ip` | `_redaction.py` |
| `detect_mac_address` | `_redaction.py` |
| `detect_url` | `_redaction.py` |
| `DockerExecutionPolicy` | `__init__.py`, `__init__.py`, `_execution.py`, `_execution.py`, `_execution.py` *(4 more)* |
| `dynamic_prompt` | `types.py`, `types.py`, `types.py` |
| `DynamicPromptMiddleware` | `types.py`, `types.py` |
| `E501` | `summarization.py`, `__init__.py`, `todo.py` |
| `EditDecision` | `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` |
| `EphemeralValue` | `types.py`, `types.py`, `types.py` |
| `ERA001` | `tool_selection.py` |
| `err` | `shell_tool.py` |
| `exc` | `_execution.py` |
| `execute` | `shell_tool.py` |
| `ExitBehavior` | `tool_call_limit.py`, `tool_call_limit.py` |
| `fallback_model` | `types.py` |
| `Field` | `tool_selection.py` |
| `FileNotFoundError` | `file_search.py`, `file_search.py` |
| `FilesystemFileSearchMiddleware` | `__init__.py`, `__init__.py`, `__init__.py`, `file_search.py`, `file_search.py` *(3 more)* |
| `fnmatch` | `file_search.py` |
| `for` | `types.py`, `types.py` |
| `format_error` | `tool_retry.py` |
| `format_tool_description` | `human_in_the_loop.py` |
| `from` | `_redaction.py`, `tool_selection.py`, `context_editing.py` |
| `FULLY` | `todo.py` |
| `function` | `types.py`, `types.py` |
| `glob_search` | `file_search.py` |
| `grep_search` | `file_search.py` |
| `hashlib` | `_redaction.py` |
| `HITL` | `human_in_the_loop.py` |
| `HITLRequest` | `human_in_the_loop.py` |
| `HITLResponse` | `human_in_the_loop.py` |
| `hook_config` | `types.py` |
| `HostExecutionPolicy` | `__init__.py`, `__init__.py`, `_execution.py`, `_execution.py`, `_execution.py` *(7 more)* |
| `HTTPError` | `tool_retry.py` |
| `HumanInTheLoopMiddleware` | `__init__.py`, `__init__.py`, `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` |
| `HumanMessage` | `summarization.py`, `summarization.py`, `summarization.py`, `summarization.py`, `model_fallback.py` *(15 more)* |
| `IMMEDIATELY` | `todo.py` |
| `IMPORTANT` | `todo.py`, `todo.py` |
| `ImportError` | `summarization.py`, `_execution.py` |
| `init_chat_model` | `model_fallback.py`, `tool_selection.py`, `tool_emulator.py` |
| `InjectedToolCallId` | `todo.py`, `todo.py`, `todo.py`, `todo.py` |
| `input` | `types.py`, `types.py` |
| `inspect` | `types.py` |
| `interrupt` | `human_in_the_loop.py` |
| `InterruptOnConfig` | `__init__.py`, `__init__.py`, `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` *(8 more)* |
| `ipaddress` | `_redaction.py` |
| `iscoroutinefunction` | `types.py` |
| `its` | `summarization.py` |
| `json` | `file_search.py`, `human_in_the_loop.py`, `_execution.py` |
| `JSON` | `file_search.py`, `human_in_the_loop.py`, `human_in_the_loop.py` |
| `JumpTo` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(6 more)* |
| `KeyError` | `file_search.py` |
| `LangChain` | `context_editing.py` |
| `langchain.agents` | `model_fallback.py`, `file_search.py`, `tool_call_limit.py`, `todo.py`, `pii.py` *(2 more)* |
| `langchain.agents.middleware` | `file_search.py`, `tool_selection.py`, `pii.py`, `tool_retry.py`, `tool_emulator.py` |
| `langchain.agents.middleware._execution` | `shell_tool.py` |
| `langchain.agents.middleware._redaction` | `shell_tool.py`, `pii.py` |
| `langchain.agents.middleware.call_tracking` | `model_call_limit.py` |
| `langchain.agents.middleware.model_fallback` | `model_fallback.py` |
| `langchain.agents.middleware.todo` | `todo.py` |
| `langchain.agents.middleware.tool_call_limit` | `tool_call_limit.py` |
| `langchain.agents.middleware.types` | `summarization.py`, `model_fallback.py`, `file_search.py`, `tool_call_limit.py`, `human_in_the_loop.py` *(10 more)* |
| `langchain.agents.structured_output` | `types.py` |
| `langchain.chat_models` | `summarization.py`, `model_fallback.py` |
| `langchain.chat_models.base` | `tool_selection.py`, `tool_emulator.py` |
| `langchain.tools` | `todo.py`, `tool_selection.py`, `shell_tool.py`, `tool_retry.py`, `tool_emulator.py` |
| `langchain_core.language_models.chat_models` | `model_fallback.py`, `types.py`, `tool_selection.py`, `tool_emulator.py` |
| `langchain_core.messages` | `summarization.py`, `types.py`, `tool_call_limit.py`, `human_in_the_loop.py`, `todo.py` *(7 more)* |
| `langchain_core.messages.human` | `summarization.py` |
| `langchain_core.messages.utils` | `summarization.py`, `context_editing.py` |
| `langchain_core.tools` | `file_search.py`, `types.py`, `todo.py`, `tool_retry.py` |
| `langchain_core.tools.base` | `shell_tool.py` |
| `langgraph.channels.ephemeral_value` | `types.py` |
| `langgraph.channels.untracked_value` | `tool_call_limit.py`, `shell_tool.py`, `model_call_limit.py` |
| `langgraph.graph.message` | `summarization.py`, `types.py` |
| `langgraph.prebuilt.tool_node` | `types.py` |
| `langgraph.runtime` | `summarization.py`, `types.py`, `tool_call_limit.py`, `human_in_the_loop.py`, `shell_tool.py` *(2 more)* |
| `langgraph.types` | `types.py`, `human_in_the_loop.py`, `todo.py`, `tool_retry.py`, `tool_emulator.py` |
| `langgraph.typing` | `types.py`, `tool_call_limit.py` |
| `Literal` | `file_search.py`, `_redaction.py`, `context_editing.py` |
| `LLM` | `tool_selection.py`, `tool_selection.py`, `tool_selection.py`, `tool_selection.py`, `tool_retry.py` *(9 more)* |
| `LLMToolEmulator` | `__init__.py`, `tool_emulator.py`, `tool_emulator.py` |
| `LLMToolSelectorMiddleware` | `__init__.py`, `tool_selection.py`, `tool_selection.py` |
| `log_before_agent` | `types.py` |
| `log_before_model` | `types.py` |
| `log_completion` | `types.py` |
| `log_latest_message` | `types.py` |
| `LOGGER` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` *(7 more)* |
| `logging` | `tool_selection.py`, `shell_tool.py` |
| `MAC` | `_redaction.py`, `pii.py`, `pii.py` |
| `Mapping` | `_execution.py`, `_execution.py`, `shell_tool.py` |
| `MASKED_URL` | `_redaction.py` |
| `MessageLikeRepresentation` | `summarization.py`, `summarization.py` |
| `method` | `types.py` |
| `model` | `types.py`, `types.py` |
| `ModelCallLimitExceededError` | `model_call_limit.py`, `model_call_limit.py`, `model_call_limit.py`, `model_call_limit.py`, `model_call_limit.py` *(1 more)* |
| `ModelCallLimitMiddleware` | `__init__.py`, `__init__.py`, `__init__.py`, `model_call_limit.py`, `model_call_limit.py` *(4 more)* |
| `ModelCallLimitState` | `model_call_limit.py`, `model_call_limit.py`, `model_call_limit.py`, `model_call_limit.py`, `model_call_limit.py` *(3 more)* |
| `ModelCallResult` | `model_fallback.py`, `model_fallback.py`, `model_fallback.py`, `types.py`, `types.py` *(18 more)* |
| `ModelFallbackMiddleware` | `__init__.py`, `__init__.py`, `__init__.py`, `model_fallback.py`, `model_fallback.py` *(3 more)* |
| `ModelRequest` | `__init__.py`, `__init__.py`, `model_fallback.py`, `model_fallback.py`, `model_fallback.py` *(48 more)* |
| `ModelResponse` | `__init__.py`, `__init__.py`, `model_fallback.py`, `model_fallback.py`, `model_fallback.py` *(32 more)* |
| `modify_args` | `types.py` |
| `my_prompt` | `types.py` |
| `MyAfterAgentMiddleware` | `types.py` |
| `MyAfterModelMiddleware` | `types.py` |
| `MyCustomState` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(3 more)* |
| `MyMiddleware` | `types.py`, `types.py` |
| `name` | `types.py`, `types.py`, `types.py`, `types.py`, `tool_call_limit.py` *(1 more)* |
| `None` | `file_search.py` |
| `NOT` | `todo.py`, `todo.py`, `todo.py`, `todo.py` |
| `NotImplementedError` | `types.py`, `types.py`, `types.py`, `types.py`, `tool_call_limit.py` *(5 more)* |
| `NotRequired` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(21 more)* |
| `OmitFromInput` | `types.py`, `types.py`, `todo.py`, `todo.py` |
| `OmitFromOutput` | `types.py` |
| `OmitFromSchema` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` |
| `ONLY` | `summarization.py`, `todo.py`, `tool_emulator.py`, `tool_emulator.py` |
| `os` | `_execution.py`, `shell_tool.py` |
| `output` | `types.py` |
| `override` | `types.py` |
| `Path` | `file_search.py`, `_execution.py`, `_execution.py`, `shell_tool.py` |
| `PATH` | `_execution.py`, `_execution.py` |
| `pathlib` | `file_search.py`, `_execution.py`, `_execution.py`, `shell_tool.py` |
| `PermissionError` | `file_search.py` |
| `PII` | `_redaction.py`, `_redaction.py`, `pii.py`, `pii.py`, `pii.py` *(32 more)* |
| `PIIDetectionError` | `__init__.py`, `_redaction.py` |
| `PIIMatch` | `_redaction.py` |
| `PIIMiddleware` | `pii.py`, `pii.py` |
| `PIPE` | `_execution.py`, `_execution.py`, `_execution.py` |
| `PlanningState` | `todo.py`, `todo.py`, `todo.py` |
| `PLW1509` | `_execution.py` |
| `POSIX` | `_execution.py`, `_execution.py`, `_execution.py` |
| `PrivateStateAttr` | `types.py`, `types.py`, `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py` *(5 more)* |
| `ProcessLookupError` | `shell_tool.py`, `shell_tool.py` |
| `Protocol` | `context_editing.py` |
| `pydantic` | `tool_selection.py`, `shell_tool.py` |
| `pydantic.json_schema` | `shell_tool.py` |
| `PYI049` | `types.py`, `types.py` |
| `PYI051` | `pii.py` |
| `queue` | `shell_tool.py` |
| `random` | `tool_retry.py` |
| `re` | `file_search.py`, `_redaction.py` |
| `REDACTED_` | `_redaction.py` |
| `REDACTED_TYPE` | `pii.py`, `pii.py` |
| `RedactionRule` | `__init__.py`, `__init__.py`, `_redaction.py`, `_redaction.py`, `_redaction.py` *(6 more)* |
| `RedactionStrategy` | `_redaction.py`, `_redaction.py`, `_redaction.py`, `_redaction.py` |
| `regex_detector` | `_redaction.py` |
| `RejectDecision` | `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` |
| `REMOVE_ALL_MESSAGES` | `summarization.py`, `summarization.py`, `summarization.py` |
| `RemoveMessage` | `summarization.py`, `summarization.py`, `summarization.py` |
| `RequestException` | `tool_retry.py`, `tool_retry.py`, `tool_retry.py` |
| `requests.exceptions` | `tool_retry.py`, `tool_retry.py` |
| `resolve` | `_redaction.py` |
| `resolve_detector` | `_redaction.py` |
| `ResolvedRedactionRule` | `_redaction.py`, `_redaction.py`, `_redaction.py`, `_redaction.py`, `_redaction.py` *(4 more)* |
| `resource` | `_execution.py` |
| `ResponseFormat` | `types.py`, `types.py`, `types.py`, `types.py` |
| `restart` | `shell_tool.py` |
| `retry_on_error` | `types.py`, `types.py` |
| `ReviewConfig` | `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py`, `human_in_the_loop.py` *(4 more)* |
| `RLIMIT_AS` | `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py` |
| `RLIMIT_CPU` | `_execution.py`, `_execution.py` |
| `RLIMIT_DATA` | `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py` |
| `root.` | `file_search.py`, `file_search.py` |
| `Runtime` | `summarization.py`, `types.py`, `tool_call_limit.py`, `human_in_the_loop.py`, `shell_tool.py` *(2 more)* |
| `RuntimeError` | `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py` *(8 more)* |
| `S105` | `context_editing.py`, `context_editing.py` |
| `S107` | `context_editing.py` |
| `S311` | `tool_retry.py` |
| `S603` | `file_search.py`, `_execution.py` |
| `search_database` | `tool_retry.py` |
| `SelectionRequest` | `tool_selection.py` |
| `SHELL_TEMP_PREFIX` | `_execution.py`, `_execution.py`, `shell_tool.py`, `shell_tool.py` |
| `shell_tool` | `shell_tool.py` |
| `SHELL_TOOL_NAME` | `shell_tool.py`, `shell_tool.py` |
| `ShellSession` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` *(2 more)* |
| `ShellToolMiddleware` | `__init__.py`, `__init__.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` |
| `ShellToolState` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` *(5 more)* |
| `should_retry` | `tool_retry.py` |
| `shutil` | `_execution.py` |
| `SIGKILL` | `shell_tool.py` |
| `signal` | `shell_tool.py` |
| `simple_response` | `types.py` |
| `SkipJsonSchema` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py` |
| `spawn` | `_execution.py`, `_execution.py`, `_execution.py`, `_execution.py` |
| `start` | `shell_tool.py` |
| `state` | `shell_tool.py`, `shell_tool.py` |
| `stop` | `shell_tool.py` |
| `subprocess` | `file_search.py`, `_execution.py`, `shell_tool.py` |
| `successful` | `model_fallback.py`, `model_fallback.py` |
| `SummarizationMiddleware` | `summarization.py`, `summarization.py`, `__init__.py`, `__init__.py`, `__init__.py` |
| `suppress` | `file_search.py` |
| `sys` | `_execution.py` |
| `SystemMessage` | `context_editing.py`, `context_editing.py`, `context_editing.py` |
| `TC002` | `types.py`, `types.py` |
| `tempfile` | `shell_tool.py` |
| `TemporaryDirectory` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` |
| `the` | `summarization.py`, `summarization.py`, `summarization.py`, `summarization.py`, `types.py` *(5 more)* |
| `there` | `human_in_the_loop.py` |
| `this` | `types.py` |
| `those` | `human_in_the_loop.py`, `tool_selection.py` |
| `threading` | `shell_tool.py` |
| `time` | `shell_tool.py`, `tool_retry.py` |
| `TimeoutExpired` | `file_search.py`, `file_search.py`, `shell_tool.py` |
| `Todo` | `todo.py` |
| `TodoListMiddleware` | `__init__.py`, `__init__.py`, `__init__.py`, `todo.py`, `todo.py` *(4 more)* |
| `TokenCounter` | `summarization.py`, `summarization.py`, `context_editing.py`, `context_editing.py`, `context_editing.py` |
| `tool` | `file_search.py`, `todo.py`, `tool_retry.py` |
| `ToolCall` | `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py` *(11 more)* |
| `ToolCallLimitExceededError` | `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py` *(3 more)* |
| `ToolCallLimitMiddleware` | `__init__.py`, `__init__.py`, `__init__.py`, `tool_call_limit.py`, `tool_call_limit.py` *(6 more)* |
| `ToolCallLimitState` | `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py` *(1 more)* |
| `ToolCallRequest` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(20 more)* |
| `ToolCallWrapper` | `types.py`, `types.py` |
| `ToolConfig` | `human_in_the_loop.py` |
| `ToolException` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` |
| `ToolMessage` | `summarization.py`, `summarization.py`, `types.py`, `types.py`, `types.py` *(69 more)* |
| `ToolMessages` | `tool_call_limit.py` |
| `ToolNode` | `types.py` |
| `ToolRetryMiddleware` | `__init__.py`, `__init__.py`, `__init__.py`, `tool_retry.py`, `tool_retry.py` *(10 more)* |
| `ToolRuntime` | `shell_tool.py`, `shell_tool.py`, `shell_tool.py`, `shell_tool.py` |
| `tools` | `tool_emulator.py` |
| `ToolSelectionResponse` | `tool_selection.py`, `tool_selection.py`, `tool_selection.py` |
| `TYPE_CHECKING` | `model_fallback.py`, `model_fallback.py`, `model_fallback.py`, `types.py`, `types.py` *(26 more)* |
| `TypeAdapter` | `tool_selection.py`, `tool_selection.py`, `tool_selection.py`, `tool_selection.py` |
| `TypeAlias` | `types.py`, `types.py`, `types.py`, `types.py` |
| `TypedDict` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(18 more)* |
| `TypeError` | `_execution.py`, `shell_tool.py` |
| `TypeVar` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(1 more)* |
| `typing` | `summarization.py`, `model_fallback.py`, `file_search.py`, `types.py`, `types.py` *(12 more)* |
| `typing_extensions` | `types.py`, `tool_call_limit.py`, `_redaction.py`, `human_in_the_loop.py`, `todo.py` *(4 more)* |
| `UnicodeDecodeError` | `file_search.py` |
| `UntrackedValue` | `tool_call_limit.py`, `tool_call_limit.py`, `tool_call_limit.py`, `shell_tool.py`, `shell_tool.py` *(4 more)* |
| `untrusted` | `_execution.py` |
| `UP007` | `tool_selection.py` |
| `uppercase_responses` | `types.py` |
| `urllib.parse` | `_redaction.py` |
| `urlparse` | `_redaction.py` |
| `uuid` | `summarization.py`, `shell_tool.py` |
| `validate_payload` | `shell_tool.py` |
| `ValueError` | `summarization.py`, `summarization.py`, `summarization.py`, `summarization.py`, `file_search.py` *(38 more)* |
| `warnings` | `summarization.py` |
| `weakref` | `shell_tool.py` |
| `with_cache` | `types.py` |
| `wrap_model_call` | `model_fallback.py`, `types.py`, `types.py`, `types.py`, `types.py` *(8 more)* |
| `wrap_tool_call` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(4 more)* |
| `WrapModelCallMiddleware` | `types.py`, `types.py` |
| `wrapped` | `types.py`, `types.py`, `types.py`, `types.py`, `types.py` *(2 more)* |
| `WrapToolCallMiddleware` | `types.py`, `types.py` |
| `write_todos` | `todo.py`, `todo.py` |
| `WRITE_TODOS_SYSTEM_PROMPT` | `todo.py`, `todo.py` |
| `WRITE_TODOS_TOOL_DESCRIPTION` | `todo.py`, `todo.py`, `todo.py` |
| `your` | `summarization.py` |

## Navigation

- **Folder Documentation**: [doc.md](./doc.md)
- **Folder Index**: [index.md](./index.md)

