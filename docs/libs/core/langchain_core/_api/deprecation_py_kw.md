# Keywords: libs/core/langchain_core/_api/deprecation.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/_api/deprecation.py`.

---

### Classs

#### `LangChainDeprecationWarning`

- **Type**: class
- **Description**: A class for issuing deprecation warnings for LangChain users.
- **Line**: 31
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:31](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Methods**: 

#### `LangChainPendingDeprecationWarning`

- **Type**: class
- **Description**: A class for issuing deprecation warnings for LangChain users.
- **Line**: 35
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:35](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Methods**: 

#### `_DeprecatedProperty`

- **Type**: class
- **Description**: A deprecated property.
- **Line**: 277
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:277](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Methods**: `__init__`, `__get__`, `__set__`, `__delete__`, `__set_name__`

### Functions

#### `__delete__`

- **Type**: function
- **Description**: Function: __delete__
- **Line**: 305
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:305](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `self`, `instance`

#### `__get__`

- **Type**: function
- **Description**: Function: __get__
- **Line**: 292
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:292](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `self`, `instance`, `owner`

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 280
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:280](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `self`, `fget`, `fset`, `fdel`, `doc`

#### `__set__`

- **Type**: function
- **Description**: Function: __set__
- **Line**: 299
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:299](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `self`, `instance`, `value`

#### `__set_name__`

- **Type**: function
- **Description**: Function: __set_name__
- **Line**: 311
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:311](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `self`, `owner`, `set_name`

#### `_validate_deprecation_params`

- **Type**: function
- **Description**: Validate the deprecation parameters.
- **Line**: 46
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:46](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `removal`, `alternative`, `alternative_import`

#### `decorator`

- **Type**: function
- **Description**: Function: decorator
- **Line**: 556
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:556](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `f`

#### `deprecate`

- **Type**: function
- **Description**: Implementation of the decorator returned by `deprecated`.
- **Line**: 143
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:143](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `obj`

#### `deprecated`

- **Type**: function
- **Description**: Decorator to mark a function, a class, or a property as deprecated.

When deprecating a classmethod, a staticmethod, or a property, the
`@deprecated` decorator should go *under* `@classmethod` and
`@s
- **Line**: 69
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:69](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `since`

#### `emit_warning`

- **Type**: function
- **Description**: Emit the warning.
- **Line**: 157
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:157](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: 

#### `finalize`

- **Type**: function
- **Description**: Wrap the wrapped function using the wrapper and update the docstring.

Args:
    wrapper: The wrapper function.
    new_doc: The new docstring.

Returns:
    The wrapped function.
- **Line**: 334
- **Reference**: [libs/core/langchain_core/_api/deprecation.py:334](../libs/core/langchain_core/_api/deprecation_docs.md)
- **Arguments**: `wrapper`, `new_doc`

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

### Identifiers

#### `ARG001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `DeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Display`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Emit`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Falsy`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `FieldInfo`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `FieldInfoV1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Finalize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Helper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Last`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Modify`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Need`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `PUBLIC`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `ParamSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `PendingDeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Same`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Unmute`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Warn`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `With`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Wrap`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `Wrapper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `__doc__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `__module__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py

#### `__orig_fdel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/_api/deprecation.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
