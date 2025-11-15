# Keywords: libs/core/langchain_core/utils/utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/utils/utils.py`.

---

### Classs

#### `MockDateTime`

- **Type**: class
- **Description**: Mock datetime.datetime.now() with a fixed datetime.
- **Line**: 91
- **Reference**: [libs/core/langchain_core/utils/utils.py:91](../libs/core/langchain_core/utils/utils_docs.md)
- **Methods**: `now`

#### `_NoDefaultType`

- **Type**: class
- **Description**: Type to indicate no default value is provided.
- **Line**: 327
- **Reference**: [libs/core/langchain_core/utils/utils.py:327](../libs/core/langchain_core/utils/utils_docs.md)
- **Methods**: 

### Functions

#### `_build_model_kwargs`

- **Type**: function
- **Description**: Build `model_kwargs` param from Pydantic constructor values.

Args:
    values: All init args passed in by user.
    all_required_field_names: All required field names for the pydantic class.

Returns
- **Line**: 217
- **Reference**: [libs/core/langchain_core/utils/utils.py:217](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `values`, `all_required_field_names`

#### `build_extra_kwargs`

- **Type**: function
- **Description**: Build extra kwargs from values and extra_kwargs.

!!! danger "DON'T USE"
    Kept for backwards-compatibility but should never have been public. Use the
    internal `_build_model_kwargs` function ins
- **Line**: 263
- **Reference**: [libs/core/langchain_core/utils/utils.py:263](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `extra_kwargs`, `values`, `all_required_field_names`

#### `check_package_version`

- **Type**: function
- **Description**: Check the version of a package.

Args:
    package: The name of the package.
    lt_version: The version must be less than this.
    lte_version: The version must be less than or equal to this.
    gt
- **Line**: 147
- **Reference**: [libs/core/langchain_core/utils/utils.py:147](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `package`, `lt_version`, `lte_version`, `gt_version`, `gte_version`

#### `convert_to_secret_str`

- **Type**: function
- **Description**: Convert a string to a SecretStr if needed.

Args:
    value: The value to convert.

Returns:
    The SecretStr value.
- **Line**: 313
- **Reference**: [libs/core/langchain_core/utils/utils.py:313](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `value`

#### `decorator`

- **Type**: function
- **Description**: Function: decorator
- **Line**: 35
- **Reference**: [libs/core/langchain_core/utils/utils.py:35](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `func`

#### `ensure_id`

- **Type**: function
- **Description**: Ensure the ID is a valid string, generating a new UUID if not provided.

Auto-generated UUIDs are prefixed by `'lc_'` to indicate they are
LangChain-generated IDs.

Args:
    id_val: Optional string I
- **Line**: 505
- **Reference**: [libs/core/langchain_core/utils/utils.py:505](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `id_val`

#### `from_env`

- **Type**: function
- **Description**: Create a factory method that gets a value from an environment variable.

Args:
    key: The environment variable to look up. If a list of keys is provided,
        the first key found in the environme
- **Line**: 368
- **Reference**: [libs/core/langchain_core/utils/utils.py:368](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: 

#### `get_from_env_fn`

- **Type**: function
- **Description**: Get a value from an environment variable.

Raises:
    ValueError: If the environment variable is not set and no default is
        provided.

Returns:
    The value from the environment.
- **Line**: 391
- **Reference**: [libs/core/langchain_core/utils/utils.py:391](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: 

#### `get_pydantic_field_names`

- **Type**: function
- **Description**: Get field names, including aliases, for a pydantic class.

Args:
    pydantic_cls: Pydantic class.

Returns:
    Field names.
- **Line**: 194
- **Reference**: [libs/core/langchain_core/utils/utils.py:194](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `pydantic_cls`

#### `get_secret_from_env`

- **Type**: function
- **Description**: Get a value from an environment variable.

Raises:
    ValueError: If the environment variable is not set and no default is
        provided.

Returns:
    The secret from the environment.
- **Line**: 460
- **Reference**: [libs/core/langchain_core/utils/utils.py:460](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: 

#### `guard_import`

- **Type**: function
- **Description**: Dynamically import a module.

Raise an exception if the module is not installed.

Args:
    module_name: The name of the module to import.
    pip_name: The name of the module to install with pip.
   
- **Line**: 117
- **Reference**: [libs/core/langchain_core/utils/utils.py:117](../libs/core/langchain_core/utils/utils_docs.md)
- **Arguments**: `module_name`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `datetime`

- **Type**: import
- **Description**: Imported module or function: datetime

#### `functools`

- **Type**: import
- **Description**: Imported module or function: functools

#### `importlib`

- **Type**: import
- **Description**: Imported module or function: importlib

#### `importlib.metadata.version`

- **Type**: import
- **Description**: Imported module or function: importlib.metadata.version

#### `langchain_core.utils.pydantic.is_pydantic_v1_subclass`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.is_pydantic_v1_subclass

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Assuming`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Auto`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Decorator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Dynamically`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Enables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Every`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Exactly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Groups`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `HTTPError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Instead`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Internal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Kept`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `ModuleNotFoundError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Secret`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Tracing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py

#### `UUID4`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/utils/utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
