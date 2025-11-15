# Documentation: test_constitutional_ai.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_constitutional_ai.py`
- **Type**: .py
- **Size**: 660 bytes
- **Lines**: 28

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

## Overview

This is a Python source file: `test_constitutional_ai.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Unit tests for the Constitutional AI chain.

## Detailed Analysis

### Functions

#### `test_critique_parsing()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
