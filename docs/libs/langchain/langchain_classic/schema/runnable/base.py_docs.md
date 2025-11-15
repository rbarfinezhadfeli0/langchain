# File Documentation: libs/langchain/langchain_classic/schema/runnable/base.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/schema/runnable/base.py`
- **Filename**: `base.py`
- **Extension**: `.py`
- **Size**: 781 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/schema/runnable/base.py`.

## Original Source

```py
from langchain_core.runnables.base import (
    Other,
    Runnable,
    RunnableBinding,
    RunnableBindingBase,
    RunnableEach,
    RunnableEachBase,
    RunnableGenerator,
    RunnableLambda,
    RunnableLike,
    RunnableParallel,
    RunnableSequence,
    RunnableSerializable,
    coerce_to_runnable,
)
from langchain_core.runnables.utils import Input, Output

# Backwards compatibility.
RunnableMap = RunnableParallel

__all__ = [
    "Input",
    "Other",
    "Output",
    "Runnable",
    "RunnableBinding",
    "RunnableBindingBase",
    "RunnableEach",
    "RunnableEachBase",
    "RunnableGenerator",
    "RunnableLambda",
    "RunnableLike",
    "RunnableMap",
    "RunnableParallel",
    "RunnableSequence",
    "RunnableSerializable",
    "coerce_to_runnable",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/schema/runnable/base.py`

This file contains 39 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.runnables.base import (`
- `langchain_core.runnables.utils import Input, Output`

## Related Files

- **Source**: [libs/langchain/langchain_classic/schema/runnable/base.py](../../../../../libs/langchain/langchain_classic/schema/runnable/base.py)
- **Keyword Index**: [base.py_kw.md](./base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

