# Keywords: libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py`.

---

### Classs

#### `MapRerankDocumentsChain`

- **Type**: class
- **Description**: Combining documents by mapping a chain over them, then reranking results.

This algorithm calls an LLMChain on each input document. The LLMChain is expected
to have an OutputParser that parses the res
- **Line**: 30
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py:30](../libs/langchain/langchain_classic/chains/combine_documents/map_rerank_docs.md)
- **Methods**: `get_output_schema`, `output_keys`, `validate_llm_output`, `get_default_document_variable_name`, `combine_docs`, `_process_results`, `_chain_type`

### Functions

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 244
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py:244](../libs/langchain/langchain_classic/chains/combine_documents/map_rerank_docs.md)
- **Arguments**: `self`

#### `_process_results`

- **Type**: function
- **Description**: Function: _process_results
- **Line**: 224
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py:224](../libs/langchain/langchain_classic/chains/combine_documents/map_rerank_docs.md)
- **Arguments**: `self`, `docs`, `results`

#### `combine_docs`

- **Type**: function
- **Description**: Combine documents in a map rerank manner.

Combine by mapping first chain over all documents, then reranking the results.

Args:
    docs: List of documents to combine
    callbacks: Callbacks to be p
- **Line**: 170
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py:170](../libs/langchain/langchain_classic/chains/combine_documents/map_rerank_docs.md)
- **Arguments**: `self`, `docs`, `callbacks`

#### `get_default_document_variable_name`

- **Type**: function
- **Description**: Get default document variable name, if not provided.
- **Line**: 146
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py:146](../libs/langchain/langchain_classic/chains/combine_documents/map_rerank_docs.md)
- **Arguments**: `cls`, `values`

#### `get_output_schema`

- **Type**: function
- **Description**: Function: get_output_schema
- **Line**: 95
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py:95](../libs/langchain/langchain_classic/chains/combine_documents/map_rerank_docs.md)
- **Arguments**: `self`, `config`

#### `output_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 110
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py:110](../libs/langchain/langchain_classic/chains/combine_documents/map_rerank_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.output_parsers.regex.RegexParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.regex.RegexParser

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

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Combining`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Intermediate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `MapRerankOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `OutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `RegexParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `_output_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `aapply_and_parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `acombine_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `algorithm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `answer_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `apply_and_parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/map_rerank.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
