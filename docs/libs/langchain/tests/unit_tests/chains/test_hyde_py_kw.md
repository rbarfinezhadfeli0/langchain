# Keywords: libs/langchain/tests/unit_tests/chains/test_hyde.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/chains/test_hyde.py`.

---

### Classs

#### `FakeEmbeddings`

- **Type**: class
- **Description**: Fake embedding class for tests.
- **Line**: 19
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:19](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Methods**: `embed_documents`, `embed_query`

#### `FakeLLM`

- **Type**: class
- **Description**: Fake LLM wrapper for testing purposes.
- **Line**: 33
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:33](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Methods**: `_generate`, `get_num_tokens`, `_llm_type`

### Functions

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 39
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:39](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Arguments**: `self`, `prompts`, `stop`, `run_manager`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 63
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:63](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Arguments**: `self`

#### `embed_documents`

- **Type**: function
- **Description**: Return random floats.
- **Line**: 23
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:23](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Return random floats.
- **Line**: 28
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:28](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Arguments**: `self`, `text`

#### `get_num_tokens`

- **Type**: function
- **Description**: Return number of tokens.
- **Line**: 58
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:58](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Arguments**: `self`, `text`

#### `test_hyde_from_llm`

- **Type**: function
- **Description**: Test loading HyDE from all prompts.
- **Line**: 68
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:68](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Arguments**: 

#### `test_hyde_from_llm_with_multiple_n`

- **Type**: function
- **Description**: Test loading HyDE from all prompts.
- **Line**: 79
- **Reference**: [libs/langchain/tests/unit_tests/chains/test_hyde.py:79](../libs/langchain/tests/unit_tests/chains/test_hyde_docs.md)
- **Arguments**: 

### Imports

#### `langchain_classic.chains.hyde.base.HypotheticalDocumentEmbedder`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.hyde.base.HypotheticalDocumentEmbedder

#### `langchain_classic.chains.hyde.prompts.PROMPT_MAP`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.hyde.prompts.PROMPT_MAP

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForLLMRun

#### `langchain_core.callbacks.manager.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForLLMRun

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.language_models.llms.BaseLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.BaseLLM

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `BaseLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `HyDE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `HypotheticalDocumentEmbedder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `_agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `default_rng`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `floats`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `from_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `generations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `hyde`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `language_models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `llms`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `loading`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `outputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `prompts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `purposes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `random`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `range`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `split`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py

#### `stop`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/chains/test_hyde.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
