# File Documentation: libs/langchain/tests/unit_tests/chains/test_constitutional_ai.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_constitutional_ai.py`
- **Filename**: `test_constitutional_ai.py`
- **Extension**: `.py`
- **Size**: 660 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_constitutional_ai.py`.

## Original Source

```py
"""Unit tests for the Constitutional AI chain."""

from langchain_classic.chains.constitutional_ai.base import ConstitutionalChain

TEXT_ONE = """ This text is bad.

Revision request: Make it better.

Revision:"""

TEXT_TWO = """ This text is bad.\n\n"""

TEXT_THREE = """ This text is bad.

Revision request: Make it better.

Revision: Better text"""


def test_critique_parsing() -> None:
    """Test parsing of critique text."""
    for text in [TEXT_ONE, TEXT_TWO, TEXT_THREE]:
        critique = ConstitutionalChain._parse_critique(text)

        assert critique.strip() == "This text is bad.", (
            f"Failed on {text} with {critique}"
        )

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_constitutional_ai.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.chains.constitutional_ai.base import ConstitutionalChain`

#### Functions

This file defines the following functions:

- `test_critique_parsing()`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_constitutional_ai.py](../../../../../libs/langchain/tests/unit_tests/chains/test_constitutional_ai.py)
- **Keyword Index**: [test_constitutional_ai.py_kw.md](./test_constitutional_ai.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

