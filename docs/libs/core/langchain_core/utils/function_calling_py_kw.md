# Keywords: libs/core/langchain_core/utils/function_calling.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/utils/function_calling.py`.

---

### Classs

#### `FunctionDescription`

- **Type**: class
- **Description**: Representation of a callable function to send to an LLM.
- **Line**: 49
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:49](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Methods**: 

#### `ToolDescription`

- **Type**: class
- **Description**: Representation of a callable function to the OpenAI API.
- **Line**: 60
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:60](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Methods**: 

### Functions

#### `_convert_any_typed_dicts_to_pydantic`

- **Type**: function
- **Description**: Function: _convert_any_typed_dicts_to_pydantic
- **Line**: 221
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:221](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `type_`

#### `_convert_json_schema_to_openai_function`

- **Type**: function
- **Description**: Converts a Pydantic model to a function description for the OpenAI API.

Args:
    schema: The JSON schema to convert.
    name: The name of the function. If not provided, the title of the schema will
- **Line**: 103
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:103](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `schema`

#### `_convert_pydantic_to_openai_function`

- **Type**: function
- **Description**: Converts a Pydantic model to a function description for the OpenAI API.

Args:
    model: The Pydantic model to convert.
    name: The name of the function. If not provided, the title of the schema wi
- **Line**: 137
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:137](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `model`

#### `_convert_python_function_to_openai_function`

- **Type**: function
- **Description**: Convert a Python function to an OpenAI function-calling API compatible dict.

Assumes the Python function has type hints and a docstring with a description. If
    the docstring has Google Python styl
- **Line**: 177
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:177](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `function`

#### `_convert_typed_dict_to_openai_function`

- **Type**: function
- **Description**: Function: _convert_typed_dict_to_openai_function
- **Line**: 208
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:208](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `typed_dict`

#### `_format_tool_to_openai_function`

- **Type**: function
- **Description**: Format tool into the OpenAI function API.

Args:
    tool: The tool to format.

Raises:
    ValueError: If the tool call schema is not supported.

Returns:
    The function description.
- **Line**: 282
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:282](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `tool`

#### `_get_python_function_name`

- **Type**: function
- **Description**: Get the name of a Python function.
- **Line**: 172
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:172](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `function`

#### `_parse_google_docstring`

- **Type**: function
- **Description**: Parse the function and argument descriptions from the docstring of a function.

Assumes the function docstring follows Google Python style guide.
- **Line**: 660
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:660](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `docstring`, `args`

#### `_py_38_safe_origin`

- **Type**: function
- **Description**: Function: _py_38_safe_origin
- **Line**: 720
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:720](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `origin`

#### `_recursive_set_additional_properties_false`

- **Type**: function
- **Description**: Function: _recursive_set_additional_properties_false
- **Line**: 739
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:739](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `schema`

#### `_rm_titles`

- **Type**: function
- **Description**: Recursively removes "title" fields from a JSON schema dictionary.

Remove "title" fields from the input JSON schema dictionary,
except when a "title" appears within a property definition under "proper
- **Line**: 69
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:69](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `kv`, `prev_key`

#### `convert_to_json_schema`

- **Type**: function
- **Description**: Convert a schema representation to a JSON schema.

Args:
    schema: The schema to convert.
    strict: If `True`, model output is guaranteed to exactly match the JSON Schema
        provided in the f
- **Line**: 513
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:513](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `schema`

#### `convert_to_openai_function`

- **Type**: function
- **Description**: Convert a raw function/class to an OpenAI function.

Args:
    function:
        A dictionary, Pydantic `BaseModel` class, `TypedDict` class, a LangChain
        `Tool` object, or a Python function. I
- **Line**: 329
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:329](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `function`

#### `convert_to_openai_tool`

- **Type**: function
- **Description**: Convert a tool-like object to an OpenAI tool schema.

[OpenAI tool schema reference](https://platform.openai.com/docs/api-reference/chat/create#chat-create-tools)

Args:
    tool:
        Either a dic
- **Line**: 455
- **Reference**: [libs/core/langchain_core/utils/function_calling.py:455](../libs/core/langchain_core/utils/function_calling_docs.md)
- **Arguments**: `tool`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections`

- **Type**: import
- **Description**: Imported module or function: collections

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Amazon`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Assumes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `BaseModelV1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `BaseModels`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Bedrock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Converse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Converts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Fiona`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `France`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Functions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Google`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Height`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Information`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Leave`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `METERS`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Methods`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py

#### `MutableMapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/function_calling.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
