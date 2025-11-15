# Documentation: libs/core/langchain_core/runnables/__init__.py

## File Metadata
- **Path**: `libs/core/langchain_core/runnables/__init__.py`
- **Type**: .py
- **Size**: 3858 bytes (3.77 KB)
- **Lines**: 136
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""LangChain **Runnable** and the **LangChain Expression Language (LCEL)**.

The LangChain Expression Language (LCEL) offers a declarative method to build
production-grade programs that harness the power of LLMs.

Programs created using LCEL and LangChain Runnables inherently support
synchronous, asynchronous, batch, and streaming operations.

Support for **async** allows servers hosting LCEL based programs to scale better
for higher concurrent loads.

**Batch** operations allow for processing multiple inputs in parallel.

**Streaming** of intermediate outputs, as they're being generated, allows for
creating more responsive UX.

This module contains schema and implementation of LangChain Runnables primitives.
"""

from typing import TYPE_CHECKING

from langchain_core._import_utils import import_attr

if TYPE_CHECKING:
    from langchain_core.runnables.base import (
        Runnable,
        RunnableBinding,
        RunnableGenerator,
        RunnableLambda,
        RunnableMap,
        RunnableParallel,
        RunnableSequence,
        RunnableSerializable,
        chain,
    )
    from langchain_core.runnables.branch import RunnableBranch
    from langchain_core.runnables.config import (
        RunnableConfig,
        ensure_config,
        get_config_list,
        patch_config,
        run_in_executor,
    )
    from langchain_core.runnables.fallbacks import RunnableWithFallbacks
    from langchain_core.runnables.history import RunnableWithMessageHistory
    from langchain_core.runnables.passthrough import (
        RunnableAssign,
        RunnablePassthrough,
        RunnablePick,
    )
    from langchain_core.runnables.router import RouterInput, RouterRunnable
    from langchain_core.runnables.utils import (
        AddableDict,
        ConfigurableField,
        ConfigurableFieldMultiOption,
        ConfigurableFieldSingleOption,
        ConfigurableFieldSpec,
        aadd,
        add,
    )

__all__ = (
    "AddableDict",
    "ConfigurableField",
    "ConfigurableFieldMultiOption",
    "ConfigurableFieldSingleOption",
    "ConfigurableFieldSpec",
    "RouterInput",
    "RouterRunnable",
    "Runnable",
    "RunnableAssign",
    "RunnableBinding",
    "RunnableBranch",
    "RunnableConfig",
    "RunnableGenerator",
    "RunnableLambda",
    "RunnableMap",
    "RunnableParallel",
    "RunnablePassthrough",
    "RunnablePick",
    "RunnableSequence",
    "RunnableSerializable",
    "RunnableWithFallbacks",
    "RunnableWithMessageHistory",
    "aadd",
    "add",
    "chain",
    "ensure_config",
    "get_config_list",
    "patch_config",
    "run_in_executor",
)

_dynamic_imports = {
    "chain": "base",
    "Runnable": "base",
    "RunnableBinding": "base",
    "RunnableGenerator": "base",
    "RunnableLambda": "base",
    "RunnableMap": "base",
    "RunnableParallel": "base",
    "RunnableSequence": "base",
    "RunnableSerializable": "base",
    "RunnableBranch": "branch",
    "RunnableConfig": "config",
    "ensure_config": "config",
    "get_config_list": "config",
    "patch_config": "config",
    "run_in_executor": "config",
    "RunnableWithFallbacks": "fallbacks",
    "RunnableWithMessageHistory": "history",
    "RunnableAssign": "passthrough",
    "RunnablePassthrough": "passthrough",
    "RunnablePick": "passthrough",
    "RouterInput": "router",
    "RouterRunnable": "router",
    "AddableDict": "utils",
    "ConfigurableField": "utils",
    "ConfigurableFieldMultiOption": "utils",
    "ConfigurableFieldSingleOption": "utils",
    "ConfigurableFieldSpec": "utils",
    "aadd": "utils",
    "add": "utils",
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
LangChain **Runnable** and the **LangChain Expression Language (LCEL)**.

The LangChain Expression Language (LCEL) offers a declarative method to build
production-grade programs that harness the power of LLMs.

Programs created using LCEL and LangChain Runnables inherently support
synchronous, asynchronous, batch, and streaming operations.

Support for **async** allows servers hosting LCEL based programs to scale better
for higher concurrent loads.

**Batch** operations allow for processing multiple inputs in parallel.

**Streaming** of intermediate outputs, as they're being generated, allows for
creating more responsive UX.

This module contains schema and implementation of LangChain Runnables primitives.


**Summary:**
- **Imports**: 31 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(attr_name)` (line 127)

#### `__dir__()` (line 134)

### Dependencies

**Imported modules:**
- `langchain_core._import_utils.import_attr`
- `langchain_core.runnables.base.Runnable`
- `langchain_core.runnables.base.RunnableBinding`
- `langchain_core.runnables.base.RunnableGenerator`
- `langchain_core.runnables.base.RunnableLambda`
- `langchain_core.runnables.base.RunnableMap`
- `langchain_core.runnables.base.RunnableParallel`
- `langchain_core.runnables.base.RunnableSequence`
- `langchain_core.runnables.base.RunnableSerializable`
- `langchain_core.runnables.base.chain`
- `langchain_core.runnables.branch.RunnableBranch`
- `langchain_core.runnables.config.RunnableConfig`
- `langchain_core.runnables.config.ensure_config`
- `langchain_core.runnables.config.get_config_list`
- `langchain_core.runnables.config.patch_config`
- `langchain_core.runnables.config.run_in_executor`
- `langchain_core.runnables.fallbacks.RunnableWithFallbacks`
- `langchain_core.runnables.history.RunnableWithMessageHistory`
- `langchain_core.runnables.passthrough.RunnableAssign`
- `langchain_core.runnables.passthrough.RunnablePassthrough`
- `langchain_core.runnables.passthrough.RunnablePick`
- `langchain_core.runnables.router.RouterInput`
- `langchain_core.runnables.router.RouterRunnable`
- `langchain_core.runnables.utils.AddableDict`
- `langchain_core.runnables.utils.ConfigurableField`
- `langchain_core.runnables.utils.ConfigurableFieldMultiOption`
- `langchain_core.runnables.utils.ConfigurableFieldSingleOption`
- `langchain_core.runnables.utils.ConfigurableFieldSpec`
- `langchain_core.runnables.utils.aadd`
- `langchain_core.runnables.utils.add`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/runnables/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
