# Keywords: libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/parent_document_retriever.py`.

---

### Classs

#### `ParentDocumentRetriever`

- **Type**: class
- **Description**: Retrieve small chunks then retrieve their parent documents.

When splitting documents for retrieval, there are often conflicting desires:

1. You may want to have small documents, so that their embedd
- **Line**: 11
- **Reference**: [libs/langchain/langchain_classic/retrievers/parent_document_retriever.py:11](../libs/langchain/langchain_classic/retrievers/parent_document_retriever_docs.md)
- **Methods**: `_split_docs_for_adding`, `add_documents`

### Functions

#### `_split_docs_for_adding`

- **Type**: function
- **Description**: Function: _split_docs_for_adding
- **Line**: 76
- **Reference**: [libs/langchain/langchain_classic/retrievers/parent_document_retriever.py:76](../libs/langchain/langchain_classic/retrievers/parent_document_retriever_docs.md)
- **Arguments**: `self`, `documents`, `ids`

#### `add_documents`

- **Type**: function
- **Description**: Adds documents to the docstore and vectorstores.

Args:
    documents: List of documents to add
    ids: Optional list of IDs for documents. If provided should be the same
        length as the list o
- **Line**: 116
- **Reference**: [libs/langchain/langchain_classic/retrievers/parent_document_retriever.py:116](../libs/langchain/langchain_classic/retrievers/parent_document_retriever_docs.md)
- **Arguments**: `self`, `documents`, `ids`, `add_to_docstore`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.retrievers.MultiVectorRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.retrievers.MultiVectorRetriever

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_text_splitters.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.TextSplitter

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `uuid`

- **Type**: import
- **Description**: Imported module or function: uuid

### Identifiers

#### `Adds`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Boolean`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Chroma`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `During`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `InMemoryStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `MUST`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `MultiVectorRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `RecursiveCharacterTextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Retrieve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `TextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `UUIDs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `VectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `_doc`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `aadd_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `accurately`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `add_start_index`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `add_to_docstore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `amset`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `balance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `child`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `child_metadata_fields`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `child_splitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `chunk_size`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/parent_document_retriever.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
