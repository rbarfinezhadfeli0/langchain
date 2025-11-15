# Keywords: libs/langchain/langchain_classic/chains/combine_documents/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/combine_documents/base.py`.

---

### Classs

#### `AnalyzeDocumentChain`

- **Type**: class
- **Description**: Chain that splits documents, then analyzes it in pieces.

This chain is parameterized by a TextSplitter and a CombineDocumentsChain.
This chain takes a single document as input, and then splits it up 
- **Line**: 176
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:176](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Methods**: `input_keys`, `output_keys`, `get_input_schema`, `get_output_schema`, `_call`

#### `BaseCombineDocumentsChain`

- **Type**: class
- **Description**: Base interface for chains combining documents.

Subclasses of this chain deal with combining documents in a variety of
ways. This base class exists to add some uniformity in the interface these types

- **Line**: 35
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:35](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Methods**: `get_input_schema`, `get_output_schema`, `input_keys`, `output_keys`, `prompt_length`, `combine_docs`, `_call`

### Functions

#### `_call`

- **Type**: function
- **Description**: Split document into chunks and pass to CombineDocumentsChain.
- **Line**: 262
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:262](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_validate_prompt`

- **Type**: function
- **Description**: Function: _validate_prompt
- **Line**: 26
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:26](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `prompt`, `document_variable_name`

#### `combine_docs`

- **Type**: function
- **Description**: Combine documents into a single string.

Args:
    docs: List[Document], the documents to combine
    **kwargs: Other parameters to use in combining documents, often
        other inputs to the prompt
- **Line**: 100
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:100](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `self`, `docs`

#### `get_input_schema`

- **Type**: function
- **Description**: Function: get_input_schema
- **Line**: 246
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:246](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `self`, `config`

#### `get_output_schema`

- **Type**: function
- **Description**: Function: get_output_schema
- **Line**: 256
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:256](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `self`, `config`

#### `input_keys`

- **Type**: function
- **Description**: Expect input key.
- **Line**: 236
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:236](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return output key.
- **Line**: 241
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:241](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `self`

#### `prompt_length`

- **Type**: function
- **Description**: Return the prompt length given the documents passed in.

This can be used by a caller to determine whether passing in a list
of documents would exceed a certain prompt length. This useful when
trying 
- **Line**: 80
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/base.py:80](../libs/langchain/langchain_classic/chains/combine_documents/base_docs.md)
- **Arguments**: `self`, `docs`

### Imports

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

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

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `langchain_core.utils.pydantic.create_model`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.create_model

#### `langchain_text_splitters.RecursiveCharacterTextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.RecursiveCharacterTextSplitter

#### `langchain_text_splitters.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.TextSplitter

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

### Identifiers

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `CombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `CombineDocumentsInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `CombineDocumentsOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Expect`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Namely`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Other`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Prepare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `RecursiveCharacterTextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `RunnableParallel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `Subclasses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `TextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `acombine_docs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `additionally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `analyzes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py

#### `assign`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
