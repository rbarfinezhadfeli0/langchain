# Keywords: libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py`.

---

### Classs

#### `MapReduceDocumentsChain`

- **Type**: class
- **Description**: Combining documents by mapping a chain over them, then combining results.

We first call `llm_chain` on each document individually, passing in the
`page_content` and any other kwargs. This is the `map
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:29](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Methods**: `get_output_schema`, `output_keys`, `get_reduce_chain`, `get_return_intermediate_steps`, `get_default_document_variable_name`, `collapse_document_chain`, `combine_document_chain`, `combine_docs`, `_chain_type`

### Functions

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 293
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:293](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `self`

#### `collapse_document_chain`

- **Type**: function
- **Description**: Kept for backward compatibility.
- **Line**: 199
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:199](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `self`

#### `combine_docs`

- **Type**: function
- **Description**: Combine documents in a map reduce manner.

Combine by mapping first chain over all documents, then reducing the results.
This reducing can be done recursively if needed (if there are many documents).
- **Line**: 224
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:224](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `self`, `docs`, `token_max`, `callbacks`

#### `combine_document_chain`

- **Type**: function
- **Description**: Kept for backward compatibility.
- **Line**: 213
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:213](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `self`

#### `get_default_document_variable_name`

- **Type**: function
- **Description**: Get default document variable name, if not provided.
- **Line**: 174
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:174](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `cls`, `values`

#### `get_output_schema`

- **Type**: function
- **Description**: Function: get_output_schema
- **Line**: 111
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:111](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `self`, `config`

#### `get_reduce_chain`

- **Type**: function
- **Description**: For backwards compatibility.
- **Line**: 141
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:141](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `cls`, `values`

#### `get_return_intermediate_steps`

- **Type**: function
- **Description**: For backwards compatibility.
- **Line**: 165
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:165](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `cls`, `values`

#### `output_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 127
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py:127](../libs/langchain/langchain_classic/chains/combine_documents/map_reduce_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.combine_documents.reduce.ReduceDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.reduce.ReduceDocumentsChain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `langchain_core.utils.pydantic.create_model`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.create_model

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `BEFORE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Collapse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Combining`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Kept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `MapReduceDocumentsOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `ReduceDocumentChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `ReduceDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Specifically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `StuffDocumentChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `StuffDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `Summarize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `_output_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `aapply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `acombine_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `aimed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `applying`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `backward`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `backwards`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_reduce.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
