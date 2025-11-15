# Keywords: libs/core/langchain_core/tools/retriever.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tools/retriever.py`.

---

### Classs

#### `RetrieverInput`

- **Type**: class
- **Description**: Input to the retriever.
- **Line**: 24
- **Reference**: [libs/core/langchain_core/tools/retriever.py:24](../libs/core/langchain_core/tools/retriever_docs.md)
- **Methods**: 

### Functions

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 30
- **Reference**: [libs/core/langchain_core/tools/retriever.py:30](../libs/core/langchain_core/tools/retriever_docs.md)
- **Arguments**: `query`, `retriever`, `document_prompt`, `document_separator`, `callbacks`, `response_format`

#### `create_retriever_tool`

- **Type**: function
- **Description**: Create a tool to do retrieval of documents.

Args:
    retriever: The retriever to use for the retrieval
    name: The name for the tool. This will be passed to the language model,
        so should b
- **Line**: 67
- **Reference**: [libs/core/langchain_core/tools/retriever.py:67](../libs/core/langchain_core/tools/retriever_docs.md)
- **Arguments**: `retriever`, `name`, `description`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `functools.partial`

- **Type**: import
- **Description**: Imported module or function: functools.partial

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.prompts.aformat_document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.aformat_document

#### `langchain_core.prompts.format_document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.format_document

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `langchain_core.tools.simple.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.simple.Tool

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `_aget_relevant_documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `aformat_document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `afunc`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `args_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `artifact`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `being`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `content_and_artifact`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `coroutine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `corresponding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `descriptive`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `document_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `document_separator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `documents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `format_document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tools/retriever.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
