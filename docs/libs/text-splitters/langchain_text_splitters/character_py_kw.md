# Keywords: libs/text-splitters/langchain_text_splitters/character.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/character.py`.

---

### Classs

#### `CharacterTextSplitter`

- **Type**: class
- **Description**: Splitting text that looks at characters.
- **Line**: 11
- **Reference**: [libs/text-splitters/langchain_text_splitters/character.py:11](../libs/text-splitters/langchain_text_splitters/character_docs.md)
- **Methods**: `__init__`, `split_text`

#### `RecursiveCharacterTextSplitter`

- **Type**: class
- **Description**: Splitting text by recursively look at characters.

Recursively tries to split by different characters to find one
that works.
- **Line**: 81
- **Reference**: [libs/text-splitters/langchain_text_splitters/character.py:81](../libs/text-splitters/langchain_text_splitters/character_docs.md)
- **Methods**: `__init__`, `_split_text`, `split_text`, `from_language`, `get_separators_for_language`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a new TextSplitter.
- **Line**: 88
- **Reference**: [libs/text-splitters/langchain_text_splitters/character.py:88](../libs/text-splitters/langchain_text_splitters/character_docs.md)
- **Arguments**: `self`, `separators`, `keep_separator`, `is_separator_regex`

#### `_split_text`

- **Type**: function
- **Description**: Split incoming text and return chunks.
- **Line**: 100
- **Reference**: [libs/text-splitters/langchain_text_splitters/character.py:100](../libs/text-splitters/langchain_text_splitters/character_docs.md)
- **Arguments**: `self`, `text`, `separators`

#### `_split_text_with_regex`

- **Type**: function
- **Description**: Function: _split_text_with_regex
- **Line**: 54
- **Reference**: [libs/text-splitters/langchain_text_splitters/character.py:54](../libs/text-splitters/langchain_text_splitters/character_docs.md)
- **Arguments**: `text`, `separator`

#### `from_language`

- **Type**: function
- **Description**: Return an instance of this class based on a specific language.

This method initializes the text splitter with language-specific separators.

Args:
    language: The language to configure the text spl
- **Line**: 154
- **Reference**: [libs/text-splitters/langchain_text_splitters/character.py:154](../libs/text-splitters/langchain_text_splitters/character_docs.md)
- **Arguments**: `cls`, `language`

#### `get_separators_for_language`

- **Type**: function
- **Description**: Retrieve a list of separators specific to the given language.

Args:
    language: The language for which to get the separators.

Returns:
    A list of separators appropriate for the specified langua
- **Line**: 172
- **Reference**: [libs/text-splitters/langchain_text_splitters/character.py:172](../libs/text-splitters/langchain_text_splitters/character_docs.md)
- **Arguments**: `language`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_text_splitters.base.Language`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.base.Language

#### `langchain_text_splitters.base.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.base.TextSplitter

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `COBOL`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `CSHARP`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Case`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Character`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `DATA`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `DIVISION`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Decide`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Detect`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `ELIXIR`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Friend`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Global`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `HASKELL`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Head`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Heading`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Horizontal`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Initial`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `JAVA`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `KOTLIN`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `LATEX`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Latex`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `MARKDOWN`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `OUTPUT`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `POWERSHELL`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `PROCEDURE`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `PROTO`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `PYTHON`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `PowerShell`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Private`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Property`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `Public`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `RUBY`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py

#### `RUST`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/character.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
