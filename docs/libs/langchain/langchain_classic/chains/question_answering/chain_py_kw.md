# Keywords: libs/langchain/langchain_classic/chains/question_answering/chain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/question_answering/chain.py`.

---

### Classs

#### `LoadingCallable`

- **Type**: class
- **Description**: Interface for loading the combine documents chain.
- **Line**: 32
- **Reference**: [libs/langchain/langchain_classic/chains/question_answering/chain.py:32](../libs/langchain/langchain_classic/chains/question_answering/chain_docs.md)
- **Methods**: `__call__`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Callable to load the combine documents chain.
- **Line**: 35
- **Reference**: [libs/langchain/langchain_classic/chains/question_answering/chain.py:35](../libs/langchain/langchain_classic/chains/question_answering/chain_docs.md)
- **Arguments**: `self`, `llm`

#### `_load_map_reduce_chain`

- **Type**: function
- **Description**: Function: _load_map_reduce_chain
- **Line**: 102
- **Reference**: [libs/langchain/langchain_classic/chains/question_answering/chain.py:102](../libs/langchain/langchain_classic/chains/question_answering/chain_docs.md)
- **Arguments**: `llm`

#### `_load_map_rerank_chain`

- **Type**: function
- **Description**: Function: _load_map_rerank_chain
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/chains/question_answering/chain.py:43](../libs/langchain/langchain_classic/chains/question_answering/chain_docs.md)
- **Arguments**: `llm`

#### `_load_refine_chain`

- **Type**: function
- **Description**: Function: _load_refine_chain
- **Line**: 186
- **Reference**: [libs/langchain/langchain_classic/chains/question_answering/chain.py:186](../libs/langchain/langchain_classic/chains/question_answering/chain_docs.md)
- **Arguments**: `llm`

#### `_load_stuff_chain`

- **Type**: function
- **Description**: Function: _load_stuff_chain
- **Line**: 73
- **Reference**: [libs/langchain/langchain_classic/chains/question_answering/chain.py:73](../libs/langchain/langchain_classic/chains/question_answering/chain_docs.md)
- **Arguments**: `llm`

#### `load_qa_chain`

- **Type**: function
- **Description**: Load question answering chain.

Args:
    llm: Language Model to use in the chain.
    chain_type: Type of document combining chain to use. Should be one of "stuff",
        "map_reduce", "map_rerank"
- **Line**: 246
- **Reference**: [libs/langchain/langchain_classic/chains/question_answering/chain.py:246](../libs/langchain/langchain_classic/chains/question_answering/chain_docs.md)
- **Arguments**: `llm`, `chain_type`, `verbose`, `callback_manager`

### Imports

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_classic.chains.ReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.ReduceDocumentsChain

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain

#### `langchain_classic.chains.combine_documents.map_rerank.MapRerankDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.map_rerank.MapRerankDocumentsChain

#### `langchain_classic.chains.combine_documents.refine.RefineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.refine.RefineDocumentsChain

#### `langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.question_answering.map_reduce_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.question_answering.map_reduce_prompt

#### `langchain_classic.chains.question_answering.map_rerank_prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.question_answering.map_rerank_prompt.PROMPT

#### `langchain_classic.chains.question_answering.refine_prompts`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.question_answering.refine_prompts

#### `langchain_classic.chains.question_answering.stuff_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.question_answering.stuff_prompt

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.BaseCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackManager

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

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
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `MapReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `MapRerankDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `ReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `RefineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_collapse_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_combine_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_question_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_reduce_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_refine_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `_refine_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `answer_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `applies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/question_answering/chain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
