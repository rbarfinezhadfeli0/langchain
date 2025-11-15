# Keywords: libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py`.

---

### Classs

#### `LLMChainExtractor`

- **Type**: class
- **Description**: LLM Chain Extractor.

Document compressor that uses an LLM chain to extract
the relevant parts of documents.
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py:51](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_docs.md)
- **Methods**: `compress_documents`, `from_llm`

#### `NoOutputParser`

- **Type**: class
- **Description**: Parse outputs that could return a null string of some sort.
- **Line**: 28
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py:28](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_docs.md)
- **Methods**: `parse`

### Functions

#### `_get_default_chain_prompt`

- **Type**: function
- **Description**: Function: _get_default_chain_prompt
- **Line**: 41
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py:41](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_docs.md)
- **Arguments**: 

#### `compress_documents`

- **Type**: function
- **Description**: Compress page content of raw documents.
- **Line**: 68
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py:68](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_docs.md)
- **Arguments**: `self`, `documents`, `query`, `callbacks`

#### `default_get_input`

- **Type**: function
- **Description**: Return the compression chain input.
- **Line**: 23
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py:23](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_docs.md)
- **Arguments**: `query`, `doc`

#### `from_llm`

- **Type**: function
- **Description**: Initialize from LLM.
- **Line**: 111
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py:111](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`, `get_input`, `llm_chain_kwargs`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 34
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py:34](../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.retrievers.document_compressors.chain_extract_prompt.prompt_template`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.retrievers.document_compressors.chain_extract_prompt.prompt_template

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

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `ARG003`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `BaseDocumentCompressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Compress`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `DocumentFilter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Extractor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `_get_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `abatch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `acompress_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `chain_extract_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `cleaned_text`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `compressed_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `compressing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `compression`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `compressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `constructing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
