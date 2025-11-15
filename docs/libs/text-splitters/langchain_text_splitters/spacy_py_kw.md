# Keywords: libs/text-splitters/langchain_text_splitters/spacy.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/spacy.py`.

---

### Classs

#### `SpacyTextSplitter`

- **Type**: class
- **Description**: Splitting text using Spacy package.

Per default, Spacy's `en_core_web_sm` model is used and
its default max_length is 1000000 (it is the length of maximum character
this model takes which can be incr
- **Line**: 24
- **Reference**: [libs/text-splitters/langchain_text_splitters/spacy.py:24](../libs/text-splitters/langchain_text_splitters/spacy_docs.md)
- **Methods**: `__init__`, `split_text`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the spacy text splitter.
- **Line**: 33
- **Reference**: [libs/text-splitters/langchain_text_splitters/spacy.py:33](../libs/text-splitters/langchain_text_splitters/spacy_docs.md)
- **Arguments**: `self`, `separator`, `pipeline`, `max_length`

#### `_make_spacy_pipeline_for_splitting`

- **Type**: function
- **Description**: Function: _make_spacy_pipeline_for_splitting
- **Line**: 59
- **Reference**: [libs/text-splitters/langchain_text_splitters/spacy.py:59](../libs/text-splitters/langchain_text_splitters/spacy_docs.md)
- **Arguments**: `pipeline`

#### `split_text`

- **Type**: function
- **Description**: Split incoming text and return chunks.
- **Line**: 50
- **Reference**: [libs/text-splitters/langchain_text_splitters/spacy.py:50](../libs/text-splitters/langchain_text_splitters/spacy_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_text_splitters.base.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.base.TextSplitter

#### `spacy`

- **Type**: import
- **Description**: Imported module or function: spacy

#### `spacy.lang.en.English`

- **Type**: import
- **Description**: Imported module or function: spacy.lang.en.English

#### `spacy.language.Language`

- **Type**: import
- **Description**: Imported module or function: spacy.language.Language

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `English`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `Spacy`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `Splitting`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `TextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `_merge_splits`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `_separator`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `_strip_whitespace`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `_tokenizer`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `accurate`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `add_pipe`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `character`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `doesn`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `en_core_web_sm`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `exclude`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `faster`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `files`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `ignores`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `incoming`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `increased`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `install`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `installed`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `lang`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `langchain_text_splitters`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `language`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `large`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `length`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py

#### `less`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/spacy.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
