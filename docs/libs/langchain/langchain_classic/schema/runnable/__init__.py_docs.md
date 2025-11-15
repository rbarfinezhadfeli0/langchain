# File Documentation: libs/langchain/langchain_classic/schema/runnable/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/schema/runnable/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,797 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/schema/runnable/__init__.py`.

## Original Source

```py
"""LangChain **Runnable** and the **LangChain Expression Language (LCEL)**.

The LangChain Expression Language (LCEL) offers a declarative method to build
production-grade programs that harness the power of LLMs.

Programs created using LCEL and LangChain Runnables inherently support
synchronous, asynchronous, batch, and streaming operations.

Support for **async** allows servers hosting LCEL based programs to scale better
for higher concurrent loads.

**Streaming** of intermediate outputs as they're being generated allows for
creating more responsive UX.

This module contains schema and implementation of LangChain Runnables primitives.
"""

from langchain_core.runnables.base import (
    Runnable,
    RunnableBinding,
    RunnableGenerator,
    RunnableLambda,
    RunnableMap,
    RunnableParallel,
    RunnableSequence,
    RunnableSerializable,
)
from langchain_core.runnables.branch import RunnableBranch
from langchain_core.runnables.config import RunnableConfig, patch_config
from langchain_core.runnables.fallbacks import RunnableWithFallbacks
from langchain_core.runnables.passthrough import RunnablePassthrough
from langchain_core.runnables.router import RouterInput, RouterRunnable
from langchain_core.runnables.utils import (
    ConfigurableField,
    ConfigurableFieldMultiOption,
    ConfigurableFieldSingleOption,
)

__all__ = [
    "ConfigurableField",
    "ConfigurableFieldMultiOption",
    "ConfigurableFieldSingleOption",
    "RouterInput",
    "RouterRunnable",
    "Runnable",
    "RunnableBinding",
    "RunnableBranch",
    "RunnableConfig",
    "RunnableGenerator",
    "RunnableLambda",
    "RunnableMap",
    "RunnableParallel",
    "RunnablePassthrough",
    "RunnableSequence",
    "RunnableSerializable",
    "RunnableWithFallbacks",
    "patch_config",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/schema/runnable/__init__.py`

This file contains 59 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.runnables.base import (`
- `langchain_core.runnables.branch import RunnableBranch`
- `langchain_core.runnables.config import RunnableConfig, patch_config`
- `langchain_core.runnables.fallbacks import RunnableWithFallbacks`
- `langchain_core.runnables.passthrough import RunnablePassthrough`
- `langchain_core.runnables.router import RouterInput, RouterRunnable`
- `langchain_core.runnables.utils import (`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/schema/runnable/__init__.py](../../../../../libs/langchain/langchain_classic/schema/runnable/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

