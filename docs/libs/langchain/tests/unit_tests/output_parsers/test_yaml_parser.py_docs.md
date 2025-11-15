# File Documentation: libs/langchain/tests/unit_tests/output_parsers/test_yaml_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_yaml_parser.py`
- **Filename**: `test_yaml_parser.py`
- **Extension**: `.py`
- **Size**: 2,629 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/output_parsers/test_yaml_parser.py`.

## Original Source

```py
"""Test yamlOutputParser."""

from enum import Enum

import pytest
from langchain_core.exceptions import OutputParserException
from pydantic import BaseModel, Field

from langchain_classic.output_parsers.yaml import YamlOutputParser


class Actions(Enum):
    SEARCH = "Search"
    CREATE = "Create"
    UPDATE = "Update"
    DELETE = "Delete"


class TestModel(BaseModel):
    action: Actions = Field(description="Action to be performed")
    action_input: str = Field(description="Input to be used in the action")
    additional_fields: str | None = Field(
        description="Additional fields",
        default=None,
    )
    for_new_lines: str = Field(description="To be used to test newlines")


# Prevent pytest from trying to run tests on TestModel
TestModel.__test__ = False  # type: ignore[attr-defined]


DEF_RESULT = """```yaml
---

action: Update
action_input: The yamlOutputParser class is powerful
additional_fields: null
for_new_lines: |
  not_escape_newline:
   escape_newline:

```"""
DEF_RESULT_NO_BACKTICKS = """
action: Update
action_input: The yamlOutputParser class is powerful
additional_fields: null
for_new_lines: |
  not_escape_newline:
   escape_newline:

"""

# action 'update' with a lowercase 'u' to test schema validation failure.
DEF_RESULT_FAIL = """```yaml
action: update
action_input: The yamlOutputParser class is powerful
additional_fields: null
```"""

DEF_EXPECTED_RESULT = TestModel(
    action=Actions.UPDATE,
    action_input="The yamlOutputParser class is powerful",
    additional_fields=None,
    for_new_lines="not_escape_newline:\n escape_newline:\n",
)


@pytest.mark.parametrize("result", [DEF_RESULT, DEF_RESULT_NO_BACKTICKS])
def test_yaml_output_parser(result: str) -> None:
    """Test yamlOutputParser."""
    yaml_parser: YamlOutputParser[TestModel] = YamlOutputParser(
        pydantic_object=TestModel,
    )

    model = yaml_parser.parse(result)
    print("parse_result:", result)  # noqa: T201
    assert model == DEF_EXPECTED_RESULT


def test_yaml_output_parser_fail() -> None:
    """Test YamlOutputParser where completion result fails schema validation."""
    yaml_parser: YamlOutputParser[TestModel] = YamlOutputParser(
        pydantic_object=TestModel,
    )

    with pytest.raises(OutputParserException) as exc_info:
        yaml_parser.parse(DEF_RESULT_FAIL)

    assert "Failed to parse TestModel from completion" in str(exc_info.value)


def test_yaml_output_parser_output_type() -> None:
    """Test YamlOutputParser OutputType."""
    yaml_parser = YamlOutputParser[TestModel](pydantic_object=TestModel)
    assert yaml_parser.OutputType is TestModel

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/output_parsers/test_yaml_parser.py`

This file contains 97 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `enum import Enum`
- `pytest`
- `langchain_core.exceptions import OutputParserException`
- `pydantic import BaseModel, Field`
- `langchain_classic.output_parsers.yaml import YamlOutputParser`

#### Classes

This file defines the following classes:

- `Actions`
- `TestModel`

#### Functions

This file defines the following functions:

- `test_yaml_output_parser(result: str)`
- `test_yaml_output_parser_fail()`
- `test_yaml_output_parser_output_type()`

#### Documentation

This file contains 7 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/output_parsers/test_yaml_parser.py](../../../../../libs/langchain/tests/unit_tests/output_parsers/test_yaml_parser.py)
- **Keyword Index**: [test_yaml_parser.py_kw.md](./test_yaml_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

