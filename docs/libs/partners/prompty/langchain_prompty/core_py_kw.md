# Keywords: libs/partners/prompty/langchain_prompty/core.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/prompty/langchain_prompty/core.py`.

---

### Classs

#### `Frontmatter`

- **Type**: class
- **Description**: Class for reading frontmatter from a string or file.
- **Line**: 288
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:288](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: `read_file`, `read`

#### `Invoker`

- **Type**: class
- **Description**: Base class for all invokers.
- **Line**: 181
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:181](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: `__init__`, `invoke`, `__call__`

#### `InvokerFactory`

- **Type**: class
- **Description**: Factory for creating invokers.
- **Line**: 202
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:202](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: `__new__`, `register`, `register_renderer`, `register_parser`, `register_executor`, `register_processor`, `__call__`, `to_dict`, `to_json`

#### `ModelSettings`

- **Type**: class
- **Description**: Model settings for a prompty model.
- **Line**: 31
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:31](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: `model_dump_safe`

#### `NoOpParser`

- **Type**: class
- **Description**: NoOp parser for invokers.
- **Line**: 195
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:195](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: `invoke`

#### `Prompty`

- **Type**: class
- **Description**: Base Prompty model.
- **Line**: 55
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:55](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: `to_safe_dict`, `to_safe_json`, `normalize`

#### `PropertySettings`

- **Type**: class
- **Description**: Property settings for a prompty model.
- **Line**: 22
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:22](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: 

#### `SimpleModel`

- **Type**: class
- **Description**: Simple model for a single item.
- **Line**: 16
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:16](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: 

#### `TemplateSettings`

- **Type**: class
- **Description**: Template settings for a prompty model.
- **Line**: 48
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:48](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Methods**: 

### Functions

#### `__call__`

- **Type**: function
- **Description**: Function: __call__
- **Line**: 250
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:250](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `type`, `name`, `prompty`, `data`

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 184
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:184](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `prompty`

#### `__new__`

- **Type**: function
- **Description**: Function: __new__
- **Line**: 211
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:211](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `cls`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 198
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:198](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `data`

#### `model_dump_safe`

- **Type**: function
- **Description**: Function: model_dump_safe
- **Line**: 39
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:39](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`

#### `normalize`

- **Type**: function
- **Description**: Function: normalize
- **Line**: 113
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:113](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `attribute`, `parent`, `env_error`

#### `param_hoisting`

- **Type**: function
- **Description**: Merge two dictionaries with hoisting of parameters from bottom to top.

Args:
    top: The top dictionary.
    bottom: The bottom dictionary.
    top_key: The key to hoist from the bottom to the top.

- **Line**: 158
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:158](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `top`, `bottom`, `top_key`

#### `read`

- **Type**: function
- **Description**: Returns dict with separated frontmatter from string.

Returned dict keys:
- attributes: extracted YAML attributes in dict form.
- body: string contents below the YAML separators
- frontmatter: string 
- **Line**: 307
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:307](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `cls`, `string`

#### `read_file`

- **Type**: function
- **Description**: Reads file at path and returns dict with separated frontmatter.
See read() for more info on dict return value.
- **Line**: 298
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:298](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `cls`, `path`

#### `register`

- **Type**: function
- **Description**: Function: register
- **Line**: 221
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:221](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `type`, `name`, `invoker`

#### `register_executor`

- **Type**: function
- **Description**: Function: register_executor
- **Line**: 244
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:244](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `name`, `executor_class`

#### `register_parser`

- **Type**: function
- **Description**: Function: register_parser
- **Line**: 241
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:241](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `name`, `parser_class`

#### `register_processor`

- **Type**: function
- **Description**: Function: register_processor
- **Line**: 247
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:247](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `name`, `processor_class`

#### `register_renderer`

- **Type**: function
- **Description**: Function: register_renderer
- **Line**: 238
- **Reference**: [libs/partners/prompty/langchain_prompty/core.py:238](../libs/partners/prompty/langchain_prompty/core_docs.md)
- **Arguments**: `self`, `name`, `renderer_class`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc`

- **Type**: import
- **Description**: Imported module or function: abc

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.FilePath`

- **Type**: import
- **Description**: Imported module or function: pydantic.FilePath

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Factory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `FilePath`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `NOOP`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `NoOp`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Property`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Reads`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Returned`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Sample`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Simple`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Template`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `Variable`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `YAML`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `__module__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_executors`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_instance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_parsers`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_processors`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_re_pattern`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_regex`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_renderers`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_yaml`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `_yaml_delim`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py

#### `as_posix`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/core.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
