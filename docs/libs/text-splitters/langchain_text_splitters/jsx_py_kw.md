# Keywords: libs/text-splitters/langchain_text_splitters/jsx.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/jsx.py`.

---

### Classs

#### `JSFrameworkTextSplitter`

- **Type**: class
- **Description**: Text splitter that handles React (JSX), Vue, and Svelte code.

This splitter extends RecursiveCharacterTextSplitter to handle
React (JSX), Vue, and Svelte code by:

1. Detecting and extracting custom 
- **Line**: 9
- **Reference**: [libs/text-splitters/langchain_text_splitters/jsx.py:9](../libs/text-splitters/langchain_text_splitters/jsx_docs.md)
- **Methods**: `__init__`, `split_text`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the JS Framework text splitter.

Args:
    separators: Optional list of custom separator strings to use
    chunk_size: Maximum size of chunks to return
    chunk_overlap: Overlap in charac
- **Line**: 28
- **Reference**: [libs/text-splitters/langchain_text_splitters/jsx.py:28](../libs/text-splitters/langchain_text_splitters/jsx_docs.md)
- **Arguments**: `self`, `separators`, `chunk_size`, `chunk_overlap`

#### `split_text`

- **Type**: function
- **Description**: Split text into chunks.

This method splits the text into chunks by:

* Extracting unique opening component tags using regex
* Creating separators list with extracted tags and JS separators
* Splittin
- **Line**: 46
- **Reference**: [libs/text-splitters/langchain_text_splitters/jsx.py:46](../libs/text-splitters/langchain_text_splitters/jsx_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_text_splitters.RecursiveCharacterTextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.RecursiveCharacterTextSplitter

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Component`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Creating`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Detecting`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Extracting`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Framework`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `JavaScript`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Overlap`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `React`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `RecursiveCharacterTextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Regex`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Splitting`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Standard`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Svelte`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Text`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `Using`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `_separators`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `along`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `boundaries`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `chunk_overlap`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `chunk_size`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `closing`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `combines`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `component`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py

#### `component_separators`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/jsx.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
