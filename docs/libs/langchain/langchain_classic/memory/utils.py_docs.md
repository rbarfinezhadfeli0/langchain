# File Documentation: libs/langchain/langchain_classic/memory/utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/memory/utils.py`
- **Filename**: `utils.py`
- **Extension**: `.py`
- **Size**: 618 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/memory/utils.py`.

## Original Source

```py
from typing import Any


def get_prompt_input_key(inputs: dict[str, Any], memory_variables: list[str]) -> str:
    """Get the prompt input key.

    Args:
        inputs: Dict[str, Any]
        memory_variables: List[str]

    Returns:
        A prompt input key.
    """
    # "stop" is a special key that can be passed as input but is not used to
    # format the prompt.
    prompt_input_keys = list(set(inputs).difference([*memory_variables, "stop"]))
    if len(prompt_input_keys) != 1:
        msg = f"One input key expected got {prompt_input_keys}"
        raise ValueError(msg)
    return prompt_input_keys[0]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/memory/utils.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`

#### Functions

This file defines the following functions:

- `get_prompt_input_key(inputs: dict[str, Any], memory_variables: list[str])`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/memory/utils.py](../../../../libs/langchain/langchain_classic/memory/utils.py)
- **Keyword Index**: [utils.py_kw.md](./utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

