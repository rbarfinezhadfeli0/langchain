# Keywords: libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py`.

---

### Classs

#### `LLMListwiseRerank`

- **Type**: class
- **Description**: Document compressor that uses `Zero-Shot Listwise Document Reranking`.

Adapted from: https://arxiv.org/pdf/2305.02156.pdf

`LLMListwiseRerank` uses a language model to rerank a list of documents base
- **Line**: 40
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py:40](../libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank_docs.md)
- **Methods**: `compress_documents`, `from_llm`

#### `RankDocuments`

- **Type**: class
- **Description**: Rank the documents by their relevance to the user question.

Rank from most to least relevant.
- **Line**: 126
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py:126](../libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank_docs.md)
- **Methods**: 

### Functions

#### `_get_prompt_input`

- **Type**: function
- **Description**: Return the compression chain input.
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py:21](../libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank_docs.md)
- **Arguments**: `input_`

#### `_parse_ranking`

- **Type**: function
- **Description**: Function: _parse_ranking
- **Line**: 34
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py:34](../libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank_docs.md)
- **Arguments**: `results`

#### `compress_documents`

- **Type**: function
- **Description**: Filter down documents based on their relevance to the query.
- **Line**: 88
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py:88](../libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank_docs.md)
- **Arguments**: `self`, `documents`, `query`, `callbacks`

#### `from_llm`

- **Type**: function
- **Description**: Create a LLMListwiseRerank document compressor from a language model.

Args:
    llm: The language model to use for filtering. **Must implement
        BaseLanguageModel.with_structured_output().**
  
- **Line**: 102
- **Reference**: [libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py:102](../libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank_docs.md)
- **Arguments**: `cls`, `llm`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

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

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.ChatPromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnableLambda`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableLambda

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Adapted`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `BaseDocumentCompressor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Listwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Rank`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Requires`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Reranking`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Sally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Shot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Sort`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Steve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Where`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `Zero`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `_default_system_tmpl`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `arxiv`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `assign`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/document_compressors/listwise_rerank.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
