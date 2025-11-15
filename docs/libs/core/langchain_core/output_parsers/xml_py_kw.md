# Keywords: libs/core/langchain_core/output_parsers/xml.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/xml.py`.

---

### Classs

#### `XMLOutputParser`

- **Type**: class
- **Description**: Parse an output using xml format.

Returns a dictionary of tags.
- **Line**: 149
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:149](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Methods**: `get_format_instructions`, `parse`, `_transform`, `_root_to_dict`, `_type`

#### `_StreamingParser`

- **Type**: class
- **Description**: Streaming parser for XML.

This implementation is pulled into a class to avoid implementation
drift between transform and atransform of the `XMLOutputParser`.
- **Line**: 42
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:42](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Methods**: `__init__`, `parse`, `close`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the streaming parser.

Args:
    parser: Parser to use for XML parsing. Can be either `'defusedxml'` or
        `'xml'`. See documentation in `XMLOutputParser` for more information.

Raises
- **Line**: 49
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:49](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `self`, `parser`

#### `_root_to_dict`

- **Type**: function
- **Description**: Converts xml tree to python dictionary.
- **Line**: 262
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:262](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `self`, `root`

#### `_transform`

- **Type**: function
- **Description**: Function: _transform
- **Line**: 246
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:246](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `self`, `input`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 277
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:277](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `self`

#### `close`

- **Type**: function
- **Description**: Close the parser.

This should be called after all chunks have been parsed.
- **Line**: 139
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:139](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `self`

#### `get_format_instructions`

- **Type**: function
- **Description**: Return the format instructions for the XML output.
- **Line**: 195
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:195](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `self`

#### `nested_element`

- **Type**: function
- **Description**: Get nested element from path.

Args:
    path: The path to the element.
    elem: The element to extract.

Returns:
    The nested element.
- **Line**: 281
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:281](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `path`, `elem`

#### `parse`

- **Type**: function
- **Description**: Parse the output of an LLM call.

Args:
    text: The output of an LLM call.

Returns:
    A `dict` representing the parsed XML.

Raises:
    OutputParserException: If the XML is not well-formed.
    
- **Line**: 199
- **Reference**: [libs/core/langchain_core/output_parsers/xml.py:199](../libs/core/langchain_core/output_parsers/xml_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `defusedxml.ElementTree`

- **Type**: import
- **Description**: Imported module or function: defusedxml.ElementTree

#### `defusedxml.ElementTree.XMLParser`

- **Type**: import
- **Description**: Imported module or function: defusedxml.ElementTree.XMLParser

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.output_parsers.transform.BaseTransformOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.transform.BaseTransformOutputParser

#### `langchain_core.runnables.utils.AddableDict`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.AddableDict

### Identifiers

#### `AddableDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `BaseTransformOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Close`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Converts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Element`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `ElementTree`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Imports`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `MULTILINE`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `ParseError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Parser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Pattern`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Remember`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Streaming`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Tags`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `TreeBuilder`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `XMLParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `XMLPullParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `_atransform`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py

#### `around`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/xml.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
