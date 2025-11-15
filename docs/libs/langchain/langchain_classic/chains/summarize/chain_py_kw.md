# Keywords: libs/langchain/langchain_classic/chains/summarize/chain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/summarize/chain.py`.

---

### Classs

#### `LoadingCallable`

- **Type**: class
- **Description**: Interface for loading the combine documents chain.
- **Line**: 25
- **Reference**: [libs/langchain/langchain_classic/chains/summarize/chain.py:25](../libs/langchain/langchain_classic/chains/summarize/chain_docs.md)
- **Methods**: `__call__`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Callable to load the combine documents chain.
- **Line**: 28
- **Reference**: [libs/langchain/langchain_classic/chains/summarize/chain.py:28](../libs/langchain/langchain_classic/chains/summarize/chain_docs.md)
- **Arguments**: `self`, `llm`

#### `_load_map_reduce_chain`

- **Type**: function
- **Description**: Function: _load_map_reduce_chain
- **Line**: 68
- **Reference**: [libs/langchain/langchain_classic/chains/summarize/chain.py:68](../libs/langchain/langchain_classic/chains/summarize/chain_docs.md)
- **Arguments**: `llm`

#### `_load_refine_chain`

- **Type**: function
- **Description**: Function: _load_refine_chain
- **Line**: 172
- **Reference**: [libs/langchain/langchain_classic/chains/summarize/chain.py:172](../libs/langchain/langchain_classic/chains/summarize/chain_docs.md)
- **Arguments**: `llm`

#### `_load_stuff_chain`

- **Type**: function
- **Description**: Function: _load_stuff_chain
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/chains/summarize/chain.py:36](../libs/langchain/langchain_classic/chains/summarize/chain_docs.md)
- **Arguments**: `llm`

#### `load_summarize_chain`

- **Type**: function
- **Description**: Load summarizing chain.

Args:
    llm: Language Model to use in the chain.
    chain_type: Type of document combining chain to use. Should be one of "stuff",
        "map_reduce", and "refine".
    v
- **Line**: 196
- **Reference**: [libs/langchain/langchain_classic/chains/summarize/chain.py:196](../libs/langchain/langchain_classic/chains/summarize/chain_docs.md)
- **Arguments**: `llm`, `chain_type`, `verbose`

### Imports

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain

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

#### `langchain_classic.chains.summarize.map_reduce_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.summarize.map_reduce_prompt

#### `langchain_classic.chains.summarize.refine_prompts`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.summarize.refine_prompts

#### `langchain_classic.chains.summarize.stuff_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.summarize.stuff_prompt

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
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `MapReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Optionally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `ReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `RefineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Token`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Variable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `_collapse_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `_reduce_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `_refine_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `applies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `chain_type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `cohesive`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `collapse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `collapse_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py

#### `collapse_documents_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/summarize/chain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
