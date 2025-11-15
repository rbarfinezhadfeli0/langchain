# Documentation: libs/core/langchain_core/utils/__init__.py

## File Metadata
- **Path**: `libs/core/langchain_core/utils/__init__.py`
- **Type**: .py
- **Size**: 3041 bytes (2.97 KB)
- **Lines**: 112
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Utility functions for LangChain.

These functions do not depend on any other LangChain module.
"""

from typing import TYPE_CHECKING

from langchain_core._import_utils import import_attr

if TYPE_CHECKING:
    # for type checking and IDE support, we include the imports here
    # but we don't want to eagerly import them at runtime
    from langchain_core.utils import image
    from langchain_core.utils.aiter import abatch_iterate
    from langchain_core.utils.env import get_from_dict_or_env, get_from_env
    from langchain_core.utils.formatting import StrictFormatter, formatter
    from langchain_core.utils.input import (
        get_bolded_text,
        get_color_mapping,
        get_colored_text,
        print_text,
    )
    from langchain_core.utils.iter import batch_iterate
    from langchain_core.utils.pydantic import pre_init
    from langchain_core.utils.strings import (
        comma_list,
        sanitize_for_postgres,
        stringify_dict,
        stringify_value,
    )
    from langchain_core.utils.utils import (
        build_extra_kwargs,
        check_package_version,
        convert_to_secret_str,
        from_env,
        get_pydantic_field_names,
        guard_import,
        mock_now,
        raise_for_status_with_text,
        secret_from_env,
        xor_args,
    )

__all__ = (
    "StrictFormatter",
    "abatch_iterate",
    "batch_iterate",
    "build_extra_kwargs",
    "check_package_version",
    "comma_list",
    "convert_to_secret_str",
    "formatter",
    "from_env",
    "get_bolded_text",
    "get_color_mapping",
    "get_colored_text",
    "get_from_dict_or_env",
    "get_from_env",
    "get_pydantic_field_names",
    "guard_import",
    "image",
    "mock_now",
    "pre_init",
    "print_text",
    "raise_for_status_with_text",
    "sanitize_for_postgres",
    "secret_from_env",
    "stringify_dict",
    "stringify_value",
    "xor_args",
)

_dynamic_imports = {
    "image": "__module__",
    "abatch_iterate": "aiter",
    "get_from_dict_or_env": "env",
    "get_from_env": "env",
    "StrictFormatter": "formatting",
    "formatter": "formatting",
    "get_bolded_text": "input",
    "get_color_mapping": "input",
    "get_colored_text": "input",
    "print_text": "input",
    "batch_iterate": "iter",
    "pre_init": "pydantic",
    "comma_list": "strings",
    "sanitize_for_postgres": "strings",
    "stringify_dict": "strings",
    "stringify_value": "strings",
    "build_extra_kwargs": "utils",
    "check_package_version": "utils",
    "convert_to_secret_str": "utils",
    "from_env": "utils",
    "get_pydantic_field_names": "utils",
    "guard_import": "utils",
    "mock_now": "utils",
    "secret_from_env": "utils",
    "xor_args": "utils",
    "raise_for_status_with_text": "utils",
}


def __getattr__(attr_name: str) -> object:
    module_name = _dynamic_imports.get(attr_name)
    result = import_attr(attr_name, module_name, __spec__.parent)
    globals()[attr_name] = result
    return result


def __dir__() -> list[str]:
    return list(__all__)

```

---

## High-Level Overview

**Module Description:**
Utility functions for LangChain.

These functions do not depend on any other LangChain module.


**Summary:**
- **Imports**: 28 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(attr_name)` (line 103)

#### `__dir__()` (line 110)

### Dependencies

**Imported modules:**
- `langchain_core._import_utils.import_attr`
- `langchain_core.utils.aiter.abatch_iterate`
- `langchain_core.utils.env.get_from_dict_or_env`
- `langchain_core.utils.env.get_from_env`
- `langchain_core.utils.formatting.StrictFormatter`
- `langchain_core.utils.formatting.formatter`
- `langchain_core.utils.image`
- `langchain_core.utils.input.get_bolded_text`
- `langchain_core.utils.input.get_color_mapping`
- `langchain_core.utils.input.get_colored_text`
- `langchain_core.utils.input.print_text`
- `langchain_core.utils.iter.batch_iterate`
- `langchain_core.utils.pydantic.pre_init`
- `langchain_core.utils.strings.comma_list`
- `langchain_core.utils.strings.sanitize_for_postgres`
- `langchain_core.utils.strings.stringify_dict`
- `langchain_core.utils.strings.stringify_value`
- `langchain_core.utils.utils.build_extra_kwargs`
- `langchain_core.utils.utils.check_package_version`
- `langchain_core.utils.utils.convert_to_secret_str`
- `langchain_core.utils.utils.from_env`
- `langchain_core.utils.utils.get_pydantic_field_names`
- `langchain_core.utils.utils.guard_import`
- `langchain_core.utils.utils.mock_now`
- `langchain_core.utils.utils.raise_for_status_with_text`
- `langchain_core.utils.utils.secret_from_env`
- `langchain_core.utils.utils.xor_args`
- `typing.TYPE_CHECKING`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/utils/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
