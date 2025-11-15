# Keywords: libs/langchain/langchain_classic/chains/qa_with_sources/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/qa_with_sources/base.py`.

---

### Classs

#### `BaseQAWithSourcesChain`

- **Type**: class
- **Description**: Question answering chain with sources over documents.
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:46](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Methods**: `from_llm`, `from_chain_type`, `input_keys`, `output_keys`, `validate_naming`, `_split_sources`, `_get_docs`, `_call`

#### `QAWithSourcesChain`

- **Type**: class
- **Description**: Question answering with sources over documents.
- **Line**: 227
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:227](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Methods**: `input_keys`, `_get_docs`, `_chain_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 153
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:153](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 258
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:258](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `self`

#### `_get_docs`

- **Type**: function
- **Description**: Get docs to run questioning over.
- **Line**: 238
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:238](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `self`, `inputs`

#### `_split_sources`

- **Type**: function
- **Description**: Split sources from answer.
- **Line**: 131
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:131](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `self`, `answer`

#### `from_chain_type`

- **Type**: function
- **Description**: Load chain from chain type.
- **Line**: 89
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:89](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `cls`, `llm`, `chain_type`, `chain_type_kwargs`

#### `from_llm`

- **Type**: function
- **Description**: Construct the chain from an LLM.
- **Line**: 59
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:59](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `cls`, `llm`, `document_prompt`, `question_prompt`, `combine_prompt`

#### `input_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 233
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:233](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return output key.
- **Line**: 116
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:116](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `self`

#### `validate_naming`

- **Type**: function
- **Description**: Fix backwards compatibility in naming.
- **Line**: 125
- **Reference**: [libs/langchain/langchain_classic/chains/qa_with_sources/base.py:125](../libs/langchain/langchain_classic/chains/qa_with_sources/base_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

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

#### `langchain_classic.chains.qa_with_sources.loading.load_qa_with_sources_chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.loading.load_qa_with_sources_chain

#### `langchain_classic.chains.qa_with_sources.map_reduce_prompt.COMBINE_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.map_reduce_prompt.COMBINE_PROMPT

#### `langchain_classic.chains.qa_with_sources.map_reduce_prompt.EXAMPLE_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.map_reduce_prompt.EXAMPLE_PROMPT

#### `langchain_classic.chains.qa_with_sources.map_reduce_prompt.QUESTION_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.qa_with_sources.map_reduce_prompt.QUESTION_PROMPT

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `IGNORECASE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `MapReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `QUESTION`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `ReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Refer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `SOURCES`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `_aget_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `_chain_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `_output_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `accepts_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `answer_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `arun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/qa_with_sources/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
