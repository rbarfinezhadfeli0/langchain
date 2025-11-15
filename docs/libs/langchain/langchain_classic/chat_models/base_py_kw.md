# Keywords: libs/langchain/langchain_classic/chat_models/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chat_models/base.py`.

---

### Classs

#### `_ConfigurableModel`

- **Type**: class
- **Description**: Class definition: _ConfigurableModel
- **Line**: 580
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:580](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Methods**: `__init__`, `__getattr__`, `_model`, `_model_params`, `with_config`, `InputType`, `invoke`, `stream`, `batch`, `batch_as_completed`

### Functions

#### `InputType`

- **Type**: function
- **Description**: Get the input type for this `Runnable`.
- **Line**: 688
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:688](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`

#### `__getattr__`

- **Type**: function
- **Description**: Function: __getattr__
- **Line**: 604
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:604](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`, `name`

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 581
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:581](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`

#### `_attempt_infer_model_provider`

- **Type**: function
- **Description**: Function: _attempt_infer_model_provider
- **Line**: 525
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:525](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `model_name`

#### `_check_pkg`

- **Type**: function
- **Description**: Function: _check_pkg
- **Line**: 568
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:568](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `pkg`

#### `_init_chat_model_helper`

- **Type**: function
- **Description**: Function: _init_chat_model_helper
- **Line**: 368
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:368](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `model`

#### `_model`

- **Type**: function
- **Description**: Function: _model
- **Line**: 634
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:634](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`, `config`

#### `_model_params`

- **Type**: function
- **Description**: Function: _model_params
- **Line**: 641
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:641](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`, `config`

#### `_parse_model`

- **Type**: function
- **Description**: Function: _parse_model
- **Line**: 549
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:549](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `model`, `model_provider`

#### `astream_log`

- **Type**: function
- **Description**: Function: astream_log
- **Line**: 892
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:892](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`, `input`, `config`

#### `batch`

- **Type**: function
- **Description**: Function: batch
- **Line**: 737
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:737](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`, `inputs`, `config`

#### `batch_as_completed`

- **Type**: function
- **Description**: Function: batch_as_completed
- **Line**: 793
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:793](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`, `inputs`, `config`

#### `bind_tools`

- **Type**: function
- **Description**: Function: bind_tools
- **Line**: 969
- **Reference**: [libs/langchain/langchain_classic/chat_models/base.py:969](../libs/langchain/langchain_classic/chat_models/base_docs.md)
- **Arguments**: `self`, `tools`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `AzureAIChatCompletionsModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `AzureChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `BaseRateLimiter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Bedrock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Bind`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `CONTRIBUTORS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatAnthropicVertex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatBedrock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatBedrockConverse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatCohere`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatDeepSeek`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatFireworks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatGoogleGenerativeAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatGroq`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatHuggingFace`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatMistralAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatNVIDIA`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatOllama`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatPerplexity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatPromptValueConcrete`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatTogether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatVertexAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatWatsonx`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `ChatXAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Common`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Configurable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Converse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Declarative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Deepseek`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Explicitly`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py

#### `Fields`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chat_models/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
