# Keywords: libs/langchain/langchain_classic/chains/retrieval_qa/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/retrieval_qa/base.py`.

---

### Classs

#### `BaseRetrievalQA`

- **Type**: class
- **Description**: Base class for question-answering chains.
- **Line**: 40
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:40](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Methods**: `input_keys`, `output_keys`, `from_llm`, `from_chain_type`, `_get_docs`, `_call`

#### `RetrievalQA`

- **Type**: class
- **Description**: Chain for question-answering against an index.

This class is deprecated. See below for an example implementation using
`create_retrieval_chain`:

    ```python
    from langchain_classic.chains impor
- **Line**: 218
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:218](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Methods**: `_get_docs`, `_chain_type`

#### `VectorDBQA`

- **Type**: class
- **Description**: Chain for question-answering against a vector database.
- **Line**: 307
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:307](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Methods**: `validate_search_type`, `_get_docs`, `_chain_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Run get_relevant_text and llm on input query.

If chain has 'return_source_documents' as 'True', returns
the retrieved documents as well under the key 'source_documents'.

Example:
```python
res = ind
- **Line**: 129
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:129](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Return the chain type.
- **Line**: 366
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:366](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Arguments**: `self`

#### `_get_docs`

- **Type**: function
- **Description**: Get docs.
- **Line**: 331
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:331](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Arguments**: `self`, `question`

#### `from_chain_type`

- **Type**: function
- **Description**: Load chain from chain type.
- **Line**: 104
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:104](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Arguments**: `cls`, `llm`, `chain_type`, `chain_type_kwargs`

#### `from_llm`

- **Type**: function
- **Description**: Initialize from LLM.
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:70](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`, `callbacks`, `llm_chain_kwargs`

#### `input_keys`

- **Type**: function
- **Description**: Input keys.
- **Line**: 57
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:57](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Output keys.
- **Line**: 62
- **Reference**: [libs/langchain/langchain_classic/chains/retrieval_qa/base.py:62](../libs/langchain/langchain_classic/chains/retrieval_qa/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.question_answering.load_qa_chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.question_answering.load_qa_chain

#### `langchain_classic.chains.question_answering.stuff_prompt.PROMPT_SELECTOR`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.question_answering.stuff_prompt.PROMPT_SELECTOR

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `langchain_core.vectorstores.VectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.VectorStore

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Database`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `FAISS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Vector`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `VectorStoreRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `Your`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `_aget_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `_chain_type_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `_output_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py

#### `accepts_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/retrieval_qa/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
