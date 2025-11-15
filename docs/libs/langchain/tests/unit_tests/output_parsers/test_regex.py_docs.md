# File Documentation: libs/langchain/tests/unit_tests/output_parsers/test_regex.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_regex.py`
- **Filename**: `test_regex.py`
- **Extension**: `.py`
- **Size**: 1,115 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/output_parsers/test_regex.py`.

## Original Source

```py
from langchain_classic.output_parsers.regex import RegexParser

# NOTE: The almost same constant variables in ./test_combining_parser.py
DEF_EXPECTED_RESULT = {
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


def test_regex_parser_parse() -> None:
    """Test regex parser parse."""
    parser = RegexParser(
        regex=r"Confidence: (A|B|C), Explanation: (.*)",
        output_keys=["confidence", "explanation"],
        default_output_key="noConfidence",
    )
    assert parser.parse(DEF_README) == DEF_EXPECTED_RESULT


def test_regex_parser_output_type() -> None:
    """Test regex parser output type is Dict[str, str]."""
    parser = RegexParser(
        regex=r"Confidence: (A|B|C), Explanation: (.*)",
        output_keys=["confidence", "explanation"],
        default_output_key="noConfidence",
    )
    assert parser.OutputType == dict[str, str]

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/output_parsers/test_regex.py`

This file contains 37 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.output_parsers.regex import RegexParser`

#### Functions

This file defines the following functions:

- `test_regex_parser_parse()`
- `test_regex_parser_output_type()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/output_parsers/test_regex.py](../../../../../libs/langchain/tests/unit_tests/output_parsers/test_regex.py)
- **Keyword Index**: [test_regex.py_kw.md](./test_regex.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

