# File Documentation: libs/core/tests/unit_tests/runnables/test_imports.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/runnables/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 1,142 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/runnables/test_imports.py`.

## Original Source

```py
from langchain_core.runnables import __all__

EXPECTED_ALL = [
    "chain",
    "AddableDict",
    "ConfigurableField",
    "ConfigurableFieldSingleOption",
    "ConfigurableFieldMultiOption",
    "ConfigurableFieldSpec",
    "ensure_config",
    "run_in_executor",
    "patch_config",
    "RouterInput",
    "RouterRunnable",
    "Runnable",
    "RunnableSerializable",
    "RunnableBinding",
    "RunnableBranch",
    "RunnableConfig",
    "RunnableGenerator",
    "RunnableLambda",
    "RunnableMap",
    "RunnableParallel",
    "RunnablePassthrough",
    "RunnableAssign",
    "RunnablePick",
    "RunnableSequence",
    "RunnableWithFallbacks",
    "RunnableWithMessageHistory",
    "get_config_list",
    "aadd",
    "add",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)


def test_imports_for_specific_funcs() -> None:
    """Test that a few specific imports in more internal namespaces."""
    # create_model implementation has been moved to langchain_core.utils.pydantic
    from langchain_core.runnables.utils import (  # type: ignore[attr-defined] # noqa: F401,PLC0415
        create_model,
    )

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/runnables/test_imports.py`

This file contains 46 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.runnables import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`
- `test_imports_for_specific_funcs()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/runnables/test_imports.py](../../../../../libs/core/tests/unit_tests/runnables/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

