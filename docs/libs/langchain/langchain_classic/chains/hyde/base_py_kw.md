# Keywords: libs/langchain/langchain_classic/chains/hyde/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/hyde/base.py`.

---

### Classs

#### `HypotheticalDocumentEmbedder`

- **Type**: class
- **Description**: Generate hypothetical document for query, and then embed that.

Based on https://arxiv.org/abs/2212.10496
- **Line**: 26
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:26](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Methods**: `input_keys`, `output_keys`, `embed_documents`, `combine_embeddings`, `embed_query`, `_call`, `from_llm`, `_chain_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Call the internal llm chain.
- **Line**: 89
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:89](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 126
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:126](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `self`

#### `combine_embeddings`

- **Type**: function
- **Description**: Combine embeddings into final embeddings.
- **Line**: 56
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:56](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `self`, `embeddings`

#### `embed_documents`

- **Type**: function
- **Description**: Call the base embeddings.
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:52](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Generate a hypothetical document and embedded it.
- **Line**: 78
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:78](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `self`, `text`

#### `from_llm`

- **Type**: function
- **Description**: Load and use LLMChain with either a specific prompt key or custom prompt.
- **Line**: 102
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:102](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `cls`, `llm`, `base_embeddings`, `prompt_key`, `custom_prompt`

#### `input_keys`

- **Type**: function
- **Description**: Input keys for Hyde's LLM chain.
- **Line**: 41
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:41](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Output keys for Hyde's LLM chain.
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/chains/hyde/base.py:46](../libs/langchain/langchain_classic/chains/hyde/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.hyde.prompts.PROMPT_MAP`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.hyde.prompts.PROMPT_MAP

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Hyde`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Hypothetical`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `NumPy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `arxiv`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `axis`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `base_embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `calculations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `consider`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `custom_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py

#### `datasets`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/hyde/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
