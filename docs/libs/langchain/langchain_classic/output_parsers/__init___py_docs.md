# Documentation: libs/langchain/langchain_classic/output_parsers/__init__.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/output_parsers/__init__.py`
- **Type**: .py
- **Size**: 2608 bytes (2.55 KB)
- **Lines**: 83
- **Last Modified**: 1763196664.0

---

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

---

## High-Level Overview

**Module Description:**
**OutputParser** classes parse the output of an LLM call.

**Summary:**
- **Imports**: 26 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 1 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(name)` (line 53)

Look up attributes dynamically.

### Dependencies

**Imported modules:**
- `langchain_classic._api.create_importer`
- `langchain_classic.output_parsers.boolean.BooleanOutputParser`
- `langchain_classic.output_parsers.combining.CombiningOutputParser`
- `langchain_classic.output_parsers.datetime.DatetimeOutputParser`
- `langchain_classic.output_parsers.enum.EnumOutputParser`
- `langchain_classic.output_parsers.fix.OutputFixingParser`
- `langchain_classic.output_parsers.pandas_dataframe.PandasDataFrameOutputParser`
- `langchain_classic.output_parsers.regex.RegexParser`
- `langchain_classic.output_parsers.regex_dict.RegexDictParser`
- `langchain_classic.output_parsers.retry.RetryOutputParser`
- `langchain_classic.output_parsers.retry.RetryWithErrorOutputParser`
- `langchain_classic.output_parsers.structured.ResponseSchema`
- `langchain_classic.output_parsers.structured.StructuredOutputParser`
- `langchain_classic.output_parsers.yaml.YamlOutputParser`
- `langchain_community.output_parsers.rail_parser.GuardrailsOutputParser`
- `langchain_core.output_parsers.CommaSeparatedListOutputParser`
- `langchain_core.output_parsers.ListOutputParser`
- `langchain_core.output_parsers.MarkdownListOutputParser`
- `langchain_core.output_parsers.NumberedListOutputParser`
- `langchain_core.output_parsers.PydanticOutputParser`
- `langchain_core.output_parsers.XMLOutputParser`
- `langchain_core.output_parsers.openai_tools.JsonOutputKeyToolsParser`
- `langchain_core.output_parsers.openai_tools.JsonOutputToolsParser`
- `langchain_core.output_parsers.openai_tools.PydanticToolsParser`
- `typing.Any`
- `typing.TYPE_CHECKING`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/output_parsers/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
