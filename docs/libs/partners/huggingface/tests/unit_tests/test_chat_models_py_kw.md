# Keywords: libs/partners/huggingface/tests/unit_tests/test_chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/huggingface/tests/unit_tests/test_chat_models.py`.

---

### Functions

#### `chat_hugging_face`

- **Type**: function
- **Description**: Function: chat_hugging_face
- **Line**: 44
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:44](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mock_resolve_id`, `mock_llm`

#### `mock_llm`

- **Type**: function
- **Description**: Function: mock_llm
- **Line**: 23
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:23](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_bind_tools`

- **Type**: function
- **Description**: Function: test_bind_tools
- **Line**: 209
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:209](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `chat_hugging_face`

#### `test_bind_tools_errors`

- **Type**: function
- **Description**: Function: test_bind_tools_errors
- **Line**: 193
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:193](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `chat_hugging_face`, `tools`, `tool_choice`, `expected_exception`, `expected_message`

#### `test_convert_dict_to_message`

- **Type**: function
- **Description**: Function: test_convert_dict_to_message
- **Line**: 162
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:162](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `msg_dict`, `expected_type`, `expected_content`

#### `test_create_chat_result`

- **Type**: function
- **Description**: Function: test_create_chat_result
- **Line**: 48
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:48](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `chat_hugging_face`

#### `test_create_message_dicts_includes_inherited_params`

- **Type**: function
- **Description**: Test that _create_message_dicts includes inherited parameters in API call.
- **Line**: 241
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:241](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `chat_hugging_face`

#### `test_default_params_includes_inherited_values`

- **Type**: function
- **Description**: Test that _default_params includes inherited max_tokens from max_new_tokens.
- **Line**: 233
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:233](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `chat_hugging_face`

#### `test_huggingface_endpoint_specific_inheritance`

- **Type**: function
- **Description**: Test HuggingFaceEndpoint specific parameter inheritance.
- **Line**: 266
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:266](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mock_llm`

#### `test_inheritance_with_empty_llm`

- **Type**: function
- **Description**: Test that inheritance handles LLM with no relevant attributes gracefully.
- **Line**: 311
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:311](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_inheritance_with_no_llm_properties`

- **Type**: function
- **Description**: Test inheritance when LLM doesn't have expected properties.
- **Line**: 294
- **Reference**: [libs/partners/huggingface/tests/unit_tests/test_chat_models.py:294](../libs/partners/huggingface/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mock_llm`

### Imports

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.FunctionMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.FunctionMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_huggingface.chat_models.ChatHuggingFace`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.chat_models.ChatHuggingFace

#### `langchain_huggingface.chat_models._convert_dict_to_message`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.chat_models._convert_dict_to_message

#### `langchain_huggingface.llms.HuggingFaceEndpoint`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.llms.HuggingFaceEndpoint

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `ChatHuggingFace`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Explicitly`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Generated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `HuggingFaceEndpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Last`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `MagicMock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Properties`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Unknown`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Unrecognized`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_convert_dict_to_message`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_create_chat_result`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_create_message_dicts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_default_params`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_is_huggingface_endpoint`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_resolve_model_id`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_to_chat_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `_to_chatml_format`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `add_generation_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `apply_chat_template`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `assert_called_once`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `assert_called_once_with`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `attrs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `auto`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/tests/unit_tests/test_chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
