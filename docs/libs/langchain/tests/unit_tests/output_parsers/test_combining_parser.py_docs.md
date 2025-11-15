# File Documentation: libs/langchain/tests/unit_tests/output_parsers/test_combining_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_combining_parser.py`
- **Filename**: `test_combining_parser.py`
- **Extension**: `.py`
- **Size**: 2,431 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/output_parsers/test_combining_parser.py`.

## Original Source

```py
"""Test in memory docstore."""

from typing import Any

from langchain_classic.output_parsers.combining import CombiningOutputParser
from langchain_classic.output_parsers.regex import RegexParser
from langchain_classic.output_parsers.structured import (
    ResponseSchema,
    StructuredOutputParser,
)

DEF_EXPECTED_RESULT = {
    "answer": "Paris",
    "source": "https://en.wikipedia.org/wiki/France",
    "confidence": "A",
    "explanation": "Paris is the capital of France according to Wikipedia.",
}

DEF_README = """```json
{
    "answer": "Paris",
    "source": "https://en.wikipedia.org/wiki/France"
}
```

//Confidence: A, Explanation: Paris is the capital of France according to Wikipedia."""


def test_combining_dict_result() -> None:
    """Test combining result."""
    parsers = [
        StructuredOutputParser(
            response_schemas=[
                ResponseSchema(
                    name="answer",
                    description="answer to the user's question",
                ),
                ResponseSchema(
                    name="source",
                    description="source used to answer the user's question",
                ),
            ],
        ),
        RegexParser(
            regex=r"Confidence: (A|B|C), Explanation: (.*)",
            output_keys=["confidence", "explanation"],
            default_output_key="noConfidence",
        ),
    ]
    combining_parser = CombiningOutputParser(parsers=parsers)
    result_dict = combining_parser.parse(DEF_README)
    assert result_dict == DEF_EXPECTED_RESULT


def test_combining_output_parser_output_type() -> None:
    """Test combining output parser output type is Dict[str, Any]."""
    parsers = [
        StructuredOutputParser(
            response_schemas=[
                ResponseSchema(
                    name="answer",
                    description="answer to the user's question",
                ),
                ResponseSchema(
                    name="source",
                    description="source used to answer the user's question",
                ),
            ],
        ),
        RegexParser(
            regex=r"Confidence: (A|B|C), Explanation: (.*)",
            output_keys=["confidence", "explanation"],
            default_output_key="noConfidence",
        ),
    ]
    combining_parser = CombiningOutputParser(parsers=parsers)
    assert combining_parser.OutputType == dict[str, Any]

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/output_parsers/test_combining_parser.py`

This file contains 78 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_classic.output_parsers.combining import CombiningOutputParser`
- `langchain_classic.output_parsers.regex import RegexParser`
- `langchain_classic.output_parsers.structured import (`

#### Functions

This file defines the following functions:

- `test_combining_dict_result()`
- `test_combining_output_parser_output_type()`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/output_parsers/test_combining_parser.py](../../../../../libs/langchain/tests/unit_tests/output_parsers/test_combining_parser.py)
- **Keyword Index**: [test_combining_parser.py_kw.md](./test_combining_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

