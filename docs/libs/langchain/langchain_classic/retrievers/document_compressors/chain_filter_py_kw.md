# Keywords: libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py`.

---

### Classs

#### `LLMChainFilter`

- **Type**: class
- **Description**: Filter that drops documents that aren't relevant to the query.
- **Line**: 35
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py:35](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_docs.md)
- **Methods**: `compress_documents`, `from_llm`

### Functions

#### `_get_default_chain_prompt`

- **Type**: function
- **Description**: Function: _get_default_chain_prompt
- **Line**: 22
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py:22](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_docs.md)
- **Arguments**: 

#### `compress_documents`

- **Type**: function
- **Description**: Filter down documents based on their relevance to the query.
- **Line**: 49
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py:49](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_docs.md)
- **Arguments**: `self`, `documents`, `query`, `callbacks`

#### `default_get_input`

- **Type**: function
- **Description**: Return the compression chain input.
- **Line**: 30
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py:30](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_docs.md)
- **Arguments**: `query`, `doc`

#### `from_llm`

- **Type**: function
- **Description**: Create a LLMChainFilter from a language model.

Args:
    llm: The language model to use for filtering.
    prompt: The prompt to use for the filter.
    kwargs: Additional arguments to pass to the co
- **Line**: 113
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py:113](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.LLMChain

#### `langchain_classic.output_parsers.boolean.BooleanOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.boolean.BooleanOutputParser

#### `langchain_classic.retrievers.document_compressors.chain_filter_prompt.prompt_template`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.retrievers.document_compressors.chain_filter_prompt.prompt_template

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.BaseDocumentCompressor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.BaseDocumentCompressor

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `BaseDocumentCompressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `BooleanOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `acompress_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `aren`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `boolean`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `chain_filter_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `compression`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `constructing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py

#### `document_compressors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
