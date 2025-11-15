# Keywords: libs/core/langchain_core/_api/beta_decorator.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/_api/beta_decorator.py`.

---

### Classs

#### `LangChainBetaWarning`

- **Type**: class
- **Description**: A class for issuing beta warnings for LangChain users.
- **Line**: 23
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:23](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Methods**: 

### Functions

#### `_fdel`

- **Type**: function
- **Description**: Function: _fdel
- **Line**: 166
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:166](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: `instance`

#### `_fget`

- **Type**: function
- **Description**: Function: _fget
- **Line**: 156
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:156](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: `instance`

#### `_fset`

- **Type**: function
- **Description**: Function: _fset
- **Line**: 161
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:161](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: `instance`, `value`

#### `beta`

- **Type**: function
- **Description**: Implementation of the decorator returned by `beta`.
- **Line**: 76
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:76](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: `obj`

#### `emit_warning`

- **Type**: function
- **Description**: Emit the warning.
- **Line**: 86
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:86](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: 

#### `finalize`

- **Type**: function
- **Description**: Wrap the wrapped function using the wrapper and update the docstring.

Args:
    wrapper: The wrapper function.
    new_doc: The new docstring.

Returns:
    The wrapped function.
- **Line**: 184
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:184](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: `wrapper`, `new_doc`

#### `suppress_langchain_beta_warning`

- **Type**: function
- **Description**: Context manager to suppress LangChainDeprecationWarning.
- **Line**: 211
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:211](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: 

#### `surface_langchain_beta_warnings`

- **Type**: function
- **Description**: Unmute LangChain beta warnings.
- **Line**: 257
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:257](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: 

#### `warn_beta`

- **Type**: function
- **Description**: Display a standardized beta annotation.

Args:
    message:
        Override the default beta message. The
        %(name)s, %(obj_type)s, %(addendum)s
        format specifiers will be replaced by th
- **Line**: 218
- **Reference**: [libs/core/langchain_core/_api/beta_decorator.py:218](../libs/core/langchain_core/_api/beta_decorator_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `functools`

- **Type**: import
- **Description**: Imported module or function: functools

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

#### `langchain_core._api.internal.is_caller_internal`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.internal.is_caller_internal

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `ARG001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `DeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Display`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Emit`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Finalize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Helper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `LangChainDeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `PUBLIC`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Same`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Unmute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Warn`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Wrap`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `Wrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `__doc__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `__init__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `__qualname__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `_addendum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `_message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `_name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `_obj_type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `_wrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `actively`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `adapted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `addendum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `appended`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/beta_decorator.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
