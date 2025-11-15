# Keywords: libs/text-splitters/langchain_text_splitters/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/base.py`.

---

### Classs

#### `Language`

- **Type**: class
- **Description**: Enum of the programming languages.
- **Line**: 303
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:303](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Methods**: 

#### `TextSplitter`

- **Type**: class
- **Description**: Interface for splitting text into chunks.
- **Line**: 44
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:44](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Methods**: `__init__`, `split_text`, `create_documents`, `split_documents`, `_join_docs`, `_merge_splits`, `from_huggingface_tokenizer`, `from_tiktoken_encoder`, `transform_documents`

#### `TokenTextSplitter`

- **Type**: class
- **Description**: Splitting text to tokens using model tokenizer.
- **Line**: 241
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:241](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Methods**: `__init__`, `split_text`

#### `Tokenizer`

- **Type**: class
- **Description**: Tokenizer data class.
- **Line**: 336
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:336](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a new TextSplitter.
- **Line**: 244
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:244](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `self`, `encoding_name`, `model_name`, `allowed_special`, `disallowed_special`

#### `_encode`

- **Type**: function
- **Description**: Function: _encode
- **Line**: 286
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:286](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `_text`

#### `_huggingface_tokenizer_length`

- **Type**: function
- **Description**: Function: _huggingface_tokenizer_length
- **Line**: 185
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:185](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `text`

#### `_join_docs`

- **Type**: function
- **Description**: Function: _join_docs
- **Line**: 119
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:119](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `self`, `docs`, `separator`

#### `_merge_splits`

- **Type**: function
- **Description**: Function: _merge_splits
- **Line**: 125
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:125](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `self`, `splits`, `separator`

#### `_tiktoken_encoder`

- **Type**: function
- **Description**: Function: _tiktoken_encoder
- **Line**: 213
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:213](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `text`

#### `create_documents`

- **Type**: function
- **Description**: Create a list of `Document` objects from a list of texts.
- **Line**: 91
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:91](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `self`, `texts`, `metadatas`

#### `from_huggingface_tokenizer`

- **Type**: function
- **Description**: Text splitter that uses Hugging Face tokenizer to count length.
- **Line**: 170
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:170](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `cls`, `tokenizer`

#### `from_tiktoken_encoder`

- **Type**: function
- **Description**: Text splitter that uses `tiktoken` encoder to count length.
- **Line**: 191
- **Reference**: [libs/text-splitters/langchain_text_splitters/base.py:191](../libs/text-splitters/langchain_text_splitters/base_docs.md)
- **Arguments**: `cls`, `encoding_name`, `model_name`, `allowed_special`, `disallowed_special`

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

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Collection`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Collection

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `collections.abc.Set`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Set

#### `copy`

- **Type**: import
- **Description**: Imported module or function: copy

#### `dataclasses.dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.dataclass

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `langchain_core.documents.BaseDocumentTransformer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.BaseDocumentTransformer

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `AbstractSet`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `BaseDocumentTransformer`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `COBOL`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `CSHARP`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Collection`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Created`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `ELIXIR`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Face`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `HASKELL`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Hugging`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `JAVA`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `KOTLIN`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Keep`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `LATEX`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `MARKDOWN`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Overlap`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `PERL`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `POWERSHELL`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `PROTO`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `PYTHON`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `PreTrainedTokenizerBase`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `RUBY`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `RUST`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `SCALA`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `SWIFT`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Splits`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `Splitting`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
