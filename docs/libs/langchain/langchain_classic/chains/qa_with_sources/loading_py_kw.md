# Keywords: libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/qa_with_sources/loading.py`.

---

### Classs

#### `LoadingCallable`

- **Type**: class
- **Description**: Interface for loading the combine documents chain.
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/loading.py:33](../libs/langchain/langchain_classic/chains/qa_with_sources/loading_docs.md)
- **Methods**: `__call__`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Callable to load the combine documents chain.
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/loading.py:36](../libs/langchain/langchain_classic/chains/qa_with_sources/loading_docs.md)
- **Arguments**: `self`, `llm`

#### `_load_map_reduce_chain`

- **Type**: function
- **Description**: Function: _load_map_reduce_chain
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/loading.py:83](../libs/langchain/langchain_classic/chains/qa_with_sources/loading_docs.md)
- **Arguments**: `llm`

#### `_load_map_rerank_chain`

- **Type**: function
- **Description**: Function: _load_map_rerank_chain
- **Line**: 44
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/loading.py:44](../libs/langchain/langchain_classic/chains/qa_with_sources/loading_docs.md)
- **Arguments**: `llm`

#### `_load_refine_chain`

- **Type**: function
- **Description**: Function: _load_refine_chain
- **Line**: 141
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/loading.py:141](../libs/langchain/langchain_classic/chains/qa_with_sources/loading_docs.md)
- **Arguments**: `llm`

#### `_load_stuff_chain`

- **Type**: function
- **Description**: Function: _load_stuff_chain
- **Line**: 64
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/loading.py:64](../libs/langchain/langchain_classic/chains/qa_with_sources/loading_docs.md)
- **Arguments**: `llm`

#### `load_qa_with_sources_chain`

- **Type**: function
- **Description**: Load a question answering with sources chain.

Args:
    llm: Language Model to use in the chain.
    chain_type: Type of document combining chain to use. Should be one of "stuff",
        "map_reduce
- **Line**: 182
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/loading.py:182](../libs/langchain/langchain_classic/chains/qa_with_sources/loading_docs.md)
- **Arguments**: `llm`, `chain_type`, `verbose`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain

#### `langchain_classic.chains.combine_documents.map_rerank.MapRerankDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.map_rerank.MapRerankDocumentsChain

#### `langchain_classic.chains.combine_documents.reduce.ReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.reduce.ReduceDocumentsChain

#### `langchain_classic.chains.combine_documents.refine.RefineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.refine.RefineDocumentsChain

#### `langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.qa_with_sources.map_reduce_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.map_reduce_prompt

#### `langchain_classic.chains.qa_with_sources.refine_prompts`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.refine_prompts

#### `langchain_classic.chains.qa_with_sources.stuff_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.stuff_prompt

#### `langchain_classic.chains.question_answering.map_rerank_prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.question_answering.map_rerank_prompt.PROMPT

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Protocol`

- **Type**: import
- **Description**: Imported module or function: typing.Protocol

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `MapReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `MapRerankDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `ReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Refer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `RefineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `_collapse_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `_func`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `_reduce_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `_refine_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `answer_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `applies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `chain_type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/loading.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
