# Keywords: libs/core/langchain_core/documents/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/documents/base.py`.

---

### Classs

#### `BaseMedia`

- **Type**: class
- **Description**: Base class for content used in retrieval and data processing workflows.

Provides common fields for content that needs to be stored, indexed, or searched.

!!! note
    For multimodal content in **cha
- **Line**: 33
- **Reference**: [libs/core/langchain_core/documents/base.py:33](../libs/core/langchain_core/documents/base_docs.md)
- **Methods**: 

#### `Blob`

- **Type**: class
- **Description**: Raw data abstraction for document loading and file processing.

Represents raw bytes or text, either in-memory or by file reference. Used
primarily by document loaders to decouple data loading from pa
- **Line**: 57
- **Reference**: [libs/core/langchain_core/documents/base.py:57](../libs/core/langchain_core/documents/base_docs.md)
- **Methods**: `source`, `check_blob_is_valid`, `as_string`, `as_bytes`, `as_bytes_io`, `from_path`, `from_data`, `__repr__`

#### `Document`

- **Type**: class
- **Description**: Class for storing a piece of text and associated metadata.

!!! note
    `Document` is for **retrieval workflows**, not chat I/O. For sending text
    to an LLM in a conversation, use message types fr
- **Line**: 283
- **Reference**: [libs/core/langchain_core/documents/base.py:283](../libs/core/langchain_core/documents/base_docs.md)
- **Methods**: `__init__`, `is_lc_serializable`, `get_lc_namespace`, `__str__`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Pass page_content in as positional or named arg.
- **Line**: 304
- **Reference**: [libs/core/langchain_core/documents/base.py:304](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `self`, `page_content`

#### `__repr__`

- **Type**: function
- **Description**: Return the blob representation.
- **Line**: 275
- **Reference**: [libs/core/langchain_core/documents/base.py:275](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `self`

#### `__str__`

- **Type**: function
- **Description**: Override `__str__` to restrict it to page_content and metadata.

Returns:
    A string representation of the `Document`.
- **Line**: 324
- **Reference**: [libs/core/langchain_core/documents/base.py:324](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `self`

#### `as_bytes`

- **Type**: function
- **Description**: Read data as bytes.

Raises:
    ValueError: If the blob cannot be represented as bytes.

Returns:
    The data as bytes.
- **Line**: 171
- **Reference**: [libs/core/langchain_core/documents/base.py:171](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `self`

#### `as_bytes_io`

- **Type**: function
- **Description**: Read data as a byte stream.

Raises:
    NotImplementedError: If the blob cannot be represented as a byte stream.

Yields:
    The data as a byte stream.
- **Line**: 190
- **Reference**: [libs/core/langchain_core/documents/base.py:190](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `self`

#### `as_string`

- **Type**: function
- **Description**: Read data as a string.

Raises:
    ValueError: If the blob cannot be represented as a string.

Returns:
    The data as a string.
- **Line**: 153
- **Reference**: [libs/core/langchain_core/documents/base.py:153](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `self`

#### `check_blob_is_valid`

- **Type**: function
- **Description**: Verify that either data or path is provided.
- **Line**: 146
- **Reference**: [libs/core/langchain_core/documents/base.py:146](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `cls`, `values`

#### `from_data`

- **Type**: function
- **Description**: Initialize the `Blob` from in-memory data.

Args:
    data: The in-memory data associated with the `Blob`
    encoding: Encoding to use if decoding the bytes into a string
    mime_type: If provided, 
- **Line**: 246
- **Reference**: [libs/core/langchain_core/documents/base.py:246](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `cls`, `data`

#### `from_path`

- **Type**: function
- **Description**: Load the blob from a path like object.

Args:
    path: Path-like object to file to be read
    encoding: Encoding to use if decoding the bytes into a string
    mime_type: If provided, will be set as
- **Line**: 209
- **Reference**: [libs/core/langchain_core/documents/base.py:209](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `cls`, `path`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    ["langchain", "schema", "document"]
- **Line**: 316
- **Reference**: [libs/core/langchain_core/documents/base.py:316](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `cls`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 311
- **Reference**: [libs/core/langchain_core/documents/base.py:311](../libs/core/langchain_core/documents/base_docs.md)
- **Arguments**: `cls`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `io.BufferedReader`

- **Type**: import
- **Description**: Imported module or function: io.BufferedReader

#### `io.BytesIO`

- **Type**: import
- **Description**: Imported module or function: io.BytesIO

#### `langchain_core.load.serializable.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.serializable.Serializable

#### `mimetypes`

- **Type**: import
- **Description**: Imported module or function: mimetypes

### Identifiers

#### `Arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `BufferedReader`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `BytesIO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Encoding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Ideally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Inspired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Location`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `MIME`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Mozilla`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Pass`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `PathLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Provides`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `PurePath`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Read`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Represents`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Text`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Unable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Unless`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Used`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/documents/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
