# Keywords: test_utils.py

**Source File**: `libs/core/tests/unit_tests/messages/test_utils.py`

## Extracted Keywords

Total keywords: 74

### Any

import pytest
from typing_extensions import override

from langchain_core

- Imported module/class
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### BaseTool

- Imported module/class
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### FakeTokenCountingModel

- Class definition
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### _MESSAGES_TO_TRIM

- Constant
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### _MESSAGES_TO_TRIM_COPY

- Constant
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### base64
import json
import re
from collections

- Imported module/class
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### create_base64_image

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### create_image_data

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### dummy_token_counter

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_messages

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_messages_openai_refusal

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_anthropic

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_bedrock_converse_image

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_developer

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_empty_list

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_empty_message

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_guard_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_invalid_block

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_invalid_format

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_json

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_mixed_content_types

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_multimodal

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_multiple_messages

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_openai_block

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_openai_image

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_openai_string

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_reasoning_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_single_message

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_string

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_tool_message

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_tool_use

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_tool_use_unicode

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_convert_to_openai_messages_vertexai_image

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_custom_token_length

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_empty_messages

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_large_message_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_large_number_of_messages

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_list_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_mixed_content_types

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_openai_format

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_string_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_tool_calls

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_count_tokens_approximately_with_names

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_filter_message

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_filter_message_exclude_tool_calls

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_filter_message_exclude_tool_calls_content_blocks

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_get_buffer_string_with_empty_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_get_buffer_string_with_function_call

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_get_buffer_string_with_mixed_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_get_buffer_string_with_structured_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_merge_message_runs_content

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_merge_message_runs_response_metadata

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_merge_message_runs_str

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_merge_message_runs_str_with_specified_separator

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_merge_message_runs_str_without_separator

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_merge_messages_tool_messages

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_allow_partial_one_message

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_allow_partial_text_splitter

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_bad_token_counter

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_bound_model_token_counter

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_exact_token_boundary

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_first_30

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_first_30_allow_partial

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_first_30_allow_partial_end_on_human

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_include_system_strategy_last_empty_messages

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_invoke

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_last_30_include_system

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_last_30_include_system_allow_partial_end_on_human

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_last_40_include_system_allow_partial

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_last_40_include_system_allow_partial_start_on_human

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_last_allow_partial_one_message

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_mixed_content_with_partial

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_partial_text_splitting

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)

### test_trim_messages_start_on_with_allow_partial

- Function/method
- Defined in: [libs/core/tests/unit_tests/messages/test_utils.py](../test_utils_docs.md)
