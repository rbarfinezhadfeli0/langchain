# Keywords: libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/output_parsers/test_openai_tools.py`.

---

### Classs

#### `AddressV1`

- **Type**: class
- **Description**: Address using Pydantic v1.
- **Line**: 1064
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:1064](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `CoordinatesV2`

- **Type**: class
- **Description**: Coordinates using Pydantic v2.
- **Line**: 1079
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:1079](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `CustomTitleTool`

- **Type**: class
- **Description**: Tool with custom title in model config.
- **Line**: 986
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:986](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `Forecast`

- **Type**: class
- **Description**: Class definition: Forecast
- **Line**: 841
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:841](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `LocationV2`

- **Type**: class
- **Description**: Location with nested coordinates using Pydantic v2.
- **Line**: 1085
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:1085](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `NameCollector`

- **Type**: class
- **Description**: record names of all people mentioned.
- **Line**: 757
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:757](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `Person`

- **Type**: class
- **Description**: Class definition: Person
- **Line**: 751
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:751](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `PersonV1`

- **Type**: class
- **Description**: Person with nested address using Pydantic v1.
- **Line**: 1071
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:1071](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `ProductV1`

- **Type**: class
- **Description**: Product with optional fields using Pydantic v1.
- **Line**: 1200
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:1200](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `ToolWithoutTitle`

- **Type**: class
- **Description**: Tool without explicit title.
- **Line**: 1018
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:1018](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `UserV2`

- **Type**: class
- **Description**: User with optional fields using Pydantic v2.
- **Line**: 1209
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:1209](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

#### `WeatherV1`

- **Type**: class
- **Description**: Weather information using Pydantic v1.
- **Line**: 904
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:904](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Methods**: 

### Functions

#### `_get_aiter`

- **Type**: function
- **Description**: Function: _get_aiter
- **Line**: 378
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:378](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Arguments**: 

#### `_get_iter`

- **Type**: function
- **Description**: Function: _get_iter
- **Line**: 366
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:366](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Arguments**: 

#### `create_message`

- **Type**: function
- **Description**: Function: create_message
- **Line**: 682
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:682](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Arguments**: 

#### `input_iter`

- **Type**: function
- **Description**: Function: input_iter
- **Line**: 372
- **Reference**: [libs/core/tests/unit_tests/output_parsers/test_openai_tools.py:372](../libs/core/tests/unit_tests/output_parsers/test_openai_tools_docs.md)
- **Arguments**: `_`

### Imports

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessageChunk

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.ToolCallChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCallChunk

#### `langchain_core.output_parsers.openai_tools.JsonOutputKeyToolsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_tools.JsonOutputKeyToolsParser

#### `langchain_core.output_parsers.openai_tools.JsonOutputToolsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_tools.JsonOutputToolsParser

#### `langchain_core.output_parsers.openai_tools.PydanticToolsParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.openai_tools.PydanticToolsParser

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Address`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Alice`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Bridge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Coordinates`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `ERROR`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Eiffel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `France`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Gate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Golden`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `High`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `JsonOutputKeyToolsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `JsonOutputToolsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Keyboard`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Laptop`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Location`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `London`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Main`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Mouse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `MyCustomToolName`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `N806`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Nested`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Paris`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Portland`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Product`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `PydanticToolsParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Software`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Springfield`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Sunny`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `ToolCallChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `Tower`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/output_parsers/test_openai_tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
