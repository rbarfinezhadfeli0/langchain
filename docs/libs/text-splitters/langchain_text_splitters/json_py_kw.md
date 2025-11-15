# Keywords: libs/text-splitters/langchain_text_splitters/json.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/json.py`.

---

### Classs

#### `RecursiveJsonSplitter`

- **Type**: class
- **Description**: Splits JSON data into smaller, structured chunks while preserving hierarchy.

This class provides methods to split JSON data into smaller dictionaries or
JSON-formatted strings based on configurable m
- **Line**: 12
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:12](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Methods**: `__init__`, `_json_size`, `_set_nested_dict`, `_list_to_dict_preprocessing`, `_json_split`, `split_json`, `split_text`, `create_documents`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the chunk size configuration for text processing.

This constructor sets up the maximum and minimum chunk sizes, ensuring that
the `min_chunk_size` defaults to a value slightly smaller than
- **Line**: 27
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:27](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `self`, `max_chunk_size`, `min_chunk_size`

#### `_json_size`

- **Type**: function
- **Description**: Calculate the size of the serialized JSON object.
- **Line**: 50
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:50](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `data`

#### `_json_split`

- **Type**: function
- **Description**: Split json into maximum size dictionaries while preserving structure.
- **Line**: 81
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:81](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `self`, `data`, `current_path`, `chunks`

#### `_list_to_dict_preprocessing`

- **Type**: function
- **Description**: Function: _list_to_dict_preprocessing
- **Line**: 65
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:65](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `self`, `data`

#### `_set_nested_dict`

- **Type**: function
- **Description**: Set a value in a nested dictionary based on the given path.
- **Line**: 55
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:55](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `d`, `path`, `value`

#### `create_documents`

- **Type**: function
- **Description**: Create a list of `Document` objects from a list of json objects (`dict`).
- **Line**: 140
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:140](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `self`, `texts`, `convert_lists`, `ensure_ascii`, `metadatas`

#### `split_json`

- **Type**: function
- **Description**: Splits JSON into a list of JSON chunks.
- **Line**: 112
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:112](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `self`, `json_data`, `convert_lists`

#### `split_text`

- **Type**: function
- **Description**: Splits JSON into a list of JSON formatted strings.
- **Line**: 128
- **Reference**: [libs/text-splitters/langchain_text_splitters/json.py:128](../libs/text-splitters/langchain_text_splitters/json_docs.md)
- **Arguments**: `self`, `json_data`, `convert_lists`, `ensure_ascii`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `copy`

- **Type**: import
- **Description**: Imported module or function: copy

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `ANN401`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `Splits`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `better`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `bound`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `chunk`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `chunk_size`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `chunking`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `chunks`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `configurable`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `convert_lists`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `converts`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `creation`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `current_path`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `deepcopy`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `derived`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `dictionaries`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/json.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
