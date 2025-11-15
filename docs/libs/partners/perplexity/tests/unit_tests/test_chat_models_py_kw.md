# Keywords: libs/partners/perplexity/tests/unit_tests/test_chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/perplexity/tests/unit_tests/test_chat_models.py`.

---

### Functions

#### `test_create_usage_metadata_basic`

- **Type**: function
- **Description**: Test _create_usage_metadata with basic token counts.
- **Line**: 301
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:301](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_create_usage_metadata_empty_dict`

- **Type**: function
- **Description**: Test _create_usage_metadata with empty token usage dict.
- **Line**: 393
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:393](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_create_usage_metadata_missing_optional_fields`

- **Type**: function
- **Description**: Test _create_usage_metadata with missing optional fields defaults to 0.
- **Line**: 376
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:376](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_create_usage_metadata_with_all_token_types`

- **Type**: function
- **Description**: Test _create_usage_metadata with all token types.

Tests reasoning tokens and citation tokens together.
- **Line**: 354
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:354](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_create_usage_metadata_with_citation_tokens`

- **Type**: function
- **Description**: Test _create_usage_metadata with citation tokens.
- **Line**: 336
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:336](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_create_usage_metadata_with_reasoning_tokens`

- **Type**: function
- **Description**: Test _create_usage_metadata with reasoning tokens.
- **Line**: 318
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:318](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_perplexity_initialization`

- **Type**: function
- **Description**: Test perplexity initialization.
- **Line**: 21
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:21](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_perplexity_invoke_includes_num_search_queries`

- **Type**: function
- **Description**: Test that invoke includes num_search_queries in response_metadata.
- **Line**: 406
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:406](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mocker`

#### `test_perplexity_invoke_without_num_search_queries`

- **Type**: function
- **Description**: Test that invoke works when num_search_queries is not provided.
- **Line**: 442
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:442](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mocker`

#### `test_perplexity_model_kwargs`

- **Type**: function
- **Description**: Function: test_perplexity_model_kwargs
- **Line**: 16
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:16](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_perplexity_model_name_param`

- **Type**: function
- **Description**: Function: test_perplexity_model_name_param
- **Line**: 11
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:11](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: 

#### `test_perplexity_stream_includes_citations`

- **Type**: function
- **Description**: Test that the stream method includes citations in the additional_kwargs.
- **Line**: 44
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:44](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mocker`

#### `test_perplexity_stream_includes_citations_and_images`

- **Type**: function
- **Description**: Test that the stream method includes citations in the additional_kwargs.
- **Line**: 91
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:91](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mocker`

#### `test_perplexity_stream_includes_citations_and_related_questions`

- **Type**: function
- **Description**: Test that the stream method includes citations in the additional_kwargs.
- **Line**: 173
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:173](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mocker`

#### `test_perplexity_stream_includes_citations_and_search_results`

- **Type**: function
- **Description**: Test that the stream method exposes `search_results` via additional_kwargs.
- **Line**: 232
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:232](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mocker`

#### `test_perplexity_stream_includes_num_search_queries`

- **Type**: function
- **Description**: Test that stream properly handles num_search_queries in usage data.
- **Line**: 477
- **Reference**: [libs/partners/perplexity/tests/unit_tests/test_chat_models.py:477](../libs/partners/perplexity/tests/unit_tests/test_chat_models_docs.md)
- **Arguments**: `mocker`

### Imports

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_perplexity.ChatPerplexity`

- **Type**: import
- **Description**: Imported module or function: langchain_perplexity.ChatPerplexity

#### `langchain_perplexity.chat_models._create_usage_metadata`

- **Type**: import
- **Description**: Imported module or function: langchain_perplexity.chat_models._create_usage_metadata

#### `pytest_mock.MockerFixture`

- **Type**: import
- **Description**: Imported module or function: pytest_mock.MockerFixture

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `unittest.mock.MagicMock`

- **Type**: import
- **Description**: Imported module or function: unittest.mock.MagicMock

### Identifiers

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `ChatPerplexity`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `MagicMock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `MockerFixture`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Perplexity`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Total`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `__iter__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `_create_usage_metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `_stream`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `additional_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `adds`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `api_key`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `assert_called_once`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `calculated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `choices`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `chunks_list`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `citation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `citation_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `citations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `completion_tokens`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `completions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `counts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `create`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py

#### `date`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/perplexity/tests/unit_tests/test_chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
