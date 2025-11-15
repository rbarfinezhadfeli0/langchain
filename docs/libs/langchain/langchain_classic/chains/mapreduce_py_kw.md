# Keywords: libs/langchain/langchain_classic/chains/mapreduce.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/mapreduce.py`.

---

### Classs

#### `MapReduceChain`

- **Type**: class
- **Description**: Map-reduce chain.
- **Line**: 40
- **Reference**: [libs/langchain/langchain_classic/chains/mapreduce.py:40](../libs/langchain/langchain_classic/chains/mapreduce_docs.md)
- **Methods**: `from_params`, `input_keys`, `output_keys`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 99
- **Reference**: [libs/langchain/langchain_classic/chains/mapreduce.py:99](../libs/langchain/langchain_classic/chains/mapreduce_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `from_params`

- **Type**: function
- **Description**: Construct a map-reduce chain that uses the chain for map and reduce.
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/chains/mapreduce.py:51](../libs/langchain/langchain_classic/chains/mapreduce_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`, `text_splitter`, `callbacks`, `combine_chain_kwargs`, `reduce_chain_kwargs`

#### `input_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 90
- **Reference**: [libs/langchain/langchain_classic/chains/mapreduce.py:90](../libs/langchain/langchain_classic/chains/mapreduce_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return output key.
- **Line**: 95
- **Reference**: [libs/langchain/langchain_classic/chains/mapreduce.py:95](../libs/langchain/langchain_classic/chains/mapreduce_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_classic.chains.ReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.ReduceDocumentsChain

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain

#### `langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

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

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_text_splitters.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.TextSplitter

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `MapReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `ReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Refer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Splits`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `Text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `TextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `_inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `combine_chain_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `combine_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `combine_documents_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `combines`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `deprecated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `doc_text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/mapreduce.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
