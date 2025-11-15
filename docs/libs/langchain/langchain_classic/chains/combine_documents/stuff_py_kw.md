# Keywords: libs/langchain/langchain_classic/chains/combine_documents/stuff.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/combine_documents/stuff.py`.

---

### Classs

#### `StuffDocumentsChain`

- **Type**: class
- **Description**: Chain that combines documents by stuffing into context.

This chain takes a list of documents and first combines them into a single string.
It does this by formatting each document into a string with 
- **Line**: 113
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:113](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Methods**: `get_default_document_variable_name`, `input_keys`, `_get_inputs`, `prompt_length`, `combine_docs`, `_chain_type`

### Functions

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 290
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:290](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Arguments**: `self`

#### `_get_inputs`

- **Type**: function
- **Description**: Construct inputs from kwargs and docs.

Format and then join all the documents together into one input with name
`self.document_variable_name`. Also pluck any additional variables
from **kwargs.

Args
- **Line**: 201
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:201](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Arguments**: `self`, `docs`

#### `combine_docs`

- **Type**: function
- **Description**: Stuff all documents into one prompt and pass to LLM.

Args:
    docs: List of documents to join together into one variable
    callbacks: Optional callbacks to pass along
    **kwargs: additional para
- **Line**: 247
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:247](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Arguments**: `self`, `docs`, `callbacks`

#### `create_stuff_documents_chain`

- **Type**: function
- **Description**: Create a chain for passing a list of Documents to a model.

Args:
    llm: Language model.
    prompt: Prompt template. Must contain input variable `"context"` (override by
        setting document_va
- **Line**: 25
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:25](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Arguments**: `llm`, `prompt`

#### `format_docs`

- **Type**: function
- **Description**: Function: format_docs
- **Line**: 88
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:88](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Arguments**: `inputs`

#### `get_default_document_variable_name`

- **Type**: function
- **Description**: Get default document variable name, if not provided.

If only one variable is present in the llm_chain.prompt,
we can infer that the formatted documents should be passed in
with this variable name.
- **Line**: 168
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:168](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Arguments**: `cls`, `values`

#### `input_keys`

- **Type**: function
- **Description**: Function: input_keys
- **Line**: 195
- **Reference**: [libs/langchain/langchain_classic/chains/combine_documents/stuff.py:195](../libs/langchain/langchain_classic/chains/combine_documents/stuff_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain

#### `langchain_classic.chains.combine_documents.base.DEFAULT_DOCUMENT_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.DEFAULT_DOCUMENT_PROMPT

#### `langchain_classic.chains.combine_documents.base.DEFAULT_DOCUMENT_SEPARATOR`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.DEFAULT_DOCUMENT_SEPARATOR

#### `langchain_classic.chains.combine_documents.base.DOCUMENTS_KEY`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base.DOCUMENTS_KEY

#### `langchain_classic.chains.combine_documents.base._validate_prompt`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.combine_documents.base._validate_prompt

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

#### `langchain_core.language_models.LanguageModelLike`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelLike

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.format_document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.format_document

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

### Identifiers

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `BaseCombineDocumentsChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Jamal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Jesse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Join`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `LCEL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `LanguageModelLike`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `SLF001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Specifically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Stuff`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Summarize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `Those`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/combine_documents/stuff.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
