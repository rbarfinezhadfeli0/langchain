# File Documentation: libs/langchain/langchain_classic/output_parsers/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 2,608 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/output_parsers/__init__.py`.

## Original Source

```py
"""**OutputParser** classes parse the output of an LLM call."""

from typing import TYPE_CHECKING, Any

from langchain_core.output_parsers import (
    CommaSeparatedListOutputParser,
    ListOutputParser,
    MarkdownListOutputParser,
    NumberedListOutputParser,
    PydanticOutputParser,
    XMLOutputParser,
)
from langchain_core.output_parsers.openai_tools import (
    JsonOutputKeyToolsParser,
    JsonOutputToolsParser,
    PydanticToolsParser,
)

from langchain_classic._api import create_importer
from langchain_classic.output_parsers.boolean import BooleanOutputParser
from langchain_classic.output_parsers.combining import CombiningOutputParser
from langchain_classic.output_parsers.datetime import DatetimeOutputParser
from langchain_classic.output_parsers.enum import EnumOutputParser
from langchain_classic.output_parsers.fix import OutputFixingParser
from langchain_classic.output_parsers.pandas_dataframe import (
    PandasDataFrameOutputParser,
)
from langchain_classic.output_parsers.regex import RegexParser
from langchain_classic.output_parsers.regex_dict import RegexDictParser
from langchain_classic.output_parsers.retry import (
    RetryOutputParser,
    RetryWithErrorOutputParser,
)
from langchain_classic.output_parsers.structured import (
    ResponseSchema,
    StructuredOutputParser,
)
from langchain_classic.output_parsers.yaml import YamlOutputParser

if TYPE_CHECKING:
    from langchain_community.output_parsers.rail_parser import GuardrailsOutputParser

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "GuardrailsOutputParser": "langchain_community.output_parsers.rail_parser",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BooleanOutputParser",
    "CombiningOutputParser",
    "CommaSeparatedListOutputParser",
    "DatetimeOutputParser",
    "EnumOutputParser",
    "GuardrailsOutputParser",
    "JsonOutputKeyToolsParser",
    "JsonOutputToolsParser",
    "ListOutputParser",
    "MarkdownListOutputParser",
    "NumberedListOutputParser",
    "OutputFixingParser",
    "PandasDataFrameOutputParser",
    "PydanticOutputParser",
    "PydanticToolsParser",
    "RegexDictParser",
    "RegexParser",
    "ResponseSchema",
    "RetryOutputParser",
    "RetryWithErrorOutputParser",
    "StructuredOutputParser",
    "XMLOutputParser",
    "YamlOutputParser",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/output_parsers/__init__.py`

This file contains 83 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_core.output_parsers import (`
- `langchain_core.output_parsers.openai_tools import (`
- `langchain_classic._api import create_importer`
- `langchain_classic.output_parsers.boolean import BooleanOutputParser`
- `langchain_classic.output_parsers.combining import CombiningOutputParser`
- `langchain_classic.output_parsers.datetime import DatetimeOutputParser`
- `langchain_classic.output_parsers.enum import EnumOutputParser`
- `langchain_classic.output_parsers.fix import OutputFixingParser`
- `langchain_classic.output_parsers.pandas_dataframe import (`
- `langchain_classic.output_parsers.regex import RegexParser`
- `langchain_classic.output_parsers.regex_dict import RegexDictParser`
- `langchain_classic.output_parsers.retry import (`
- `langchain_classic.output_parsers.structured import (`
- `langchain_classic.output_parsers.yaml import YamlOutputParser`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/output_parsers/__init__.py](../../../../libs/langchain/langchain_classic/output_parsers/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

