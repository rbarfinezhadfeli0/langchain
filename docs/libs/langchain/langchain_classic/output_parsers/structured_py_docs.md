# Documentation: libs/langchain/langchain_classic/output_parsers/structured.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/output_parsers/structured.py`
- **Type**: .py
- **Size**: 3465 bytes (3.38 KB)
- **Lines**: 117
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

from typing import Any

from langchain_core.output_parsers import BaseOutputParser
from langchain_core.output_parsers.json import parse_and_check_json_markdown
from pydantic import BaseModel
from typing_extensions import override

from langchain_classic.output_parsers.format_instructions import (
    STRUCTURED_FORMAT_INSTRUCTIONS,
    STRUCTURED_FORMAT_SIMPLE_INSTRUCTIONS,
)

line_template = '\t"{name}": {type}  // {description}'


class ResponseSchema(BaseModel):
    """Schema for a response from a structured output parser."""

    name: str
    """The name of the schema."""
    description: str
    """The description of the schema."""
    type: str = "string"
    """The type of the response."""


def _get_sub_string(schema: ResponseSchema) -> str:
    return line_template.format(
        name=schema.name,
        description=schema.description,
        type=schema.type,
    )


class StructuredOutputParser(BaseOutputParser[dict[str, Any]]):
    """Parse the output of an LLM call to a structured output."""

    response_schemas: list[ResponseSchema]
    """The schemas for the response."""

    @classmethod
    def from_response_schemas(
        cls,
        response_schemas: list[ResponseSchema],
    ) -> StructuredOutputParser:
        """Create a StructuredOutputParser from a list of ResponseSchema.

        Args:
            response_schemas: The schemas for the response.

        Returns:
            An instance of StructuredOutputParser.
        """
        return cls(response_schemas=response_schemas)

    def get_format_instructions(
        self,
        only_json: bool = False,  # noqa: FBT001,FBT002
    ) -> str:
        """Get format instructions for the output parser.

        Example:
        ```python
        from langchain_classic.output_parsers.structured import (
            StructuredOutputParser, ResponseSchema
        )

        response_schemas = [
            ResponseSchema(
                name="foo",
                description="a list of strings",
                type="List[string]"
                ),
            ResponseSchema(
                name="bar",
                description="a string",
                type="string"
                ),
        ]

        parser = StructuredOutputParser.from_response_schemas(response_schemas)

        print(parser.get_format_instructions())  # noqa: T201

        output:
        # The output should be a Markdown code snippet formatted in the following
        # schema, including the leading and trailing "```json" and "```":
        #
        # ```json
        # {
        #     "foo": List[string]  // a list of strings
        #     "bar": string  // a string
        # }
        # ```

        Args:
            only_json: If `True`, only the json in the Markdown code snippet
                will be returned, without the introducing text.
        """
        schema_str = "\n".join(
            [_get_sub_string(schema) for schema in self.response_schemas],
        )
        if only_json:
            return STRUCTURED_FORMAT_SIMPLE_INSTRUCTIONS.format(format=schema_str)
        return STRUCTURED_FORMAT_INSTRUCTIONS.format(format=schema_str)

    @override
    def parse(self, text: str) -> dict[str, Any]:
        expected_keys = [rs.name for rs in self.response_schemas]
        return parse_and_check_json_markdown(text, expected_keys)

    @property
    def _type(self) -> str:
        return "structured"

```

---

## High-Level Overview

**Module Description:**
Schema for a response from a structured output parser.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Classes

#### `ResponseSchema` (line 18)

Schema for a response from a structured output parser.

#### `StructuredOutputParser` (line 37)

Parse the output of an LLM call to a structured output.

**Methods**: `from_response_schemas`, `get_format_instructions`, `parse`, `_type`

### Functions

#### `_get_sub_string(schema)` (line 29)

#### `from_response_schemas(cls, response_schemas)` (line 44)

Create a StructuredOutputParser from a list of ResponseSchema.

Args:
    response_schemas: The schemas for the response.

Returns:
    An instance of StructuredOutputParser.

#### `get_format_instructions(self, only_json)` (line 58)

Get format instructions for the output parser.

Example:
```python
from langchain_classic.output_parsers.structured import (
    StructuredOutputParser, ResponseSchema
)

response_schemas = [
    ResponseSchema(
        name="foo",
        description="a list of strings",
        type="List[string]"
        ),
    ResponseSchema(
        name="bar",
        description="a string",
        type="string"
        ),
]

parser = StructuredOutputParser.from_response_schemas(response_schemas)

print(p

#### `parse(self, text)` (line 110)

#### `_type(self)` (line 115)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_classic.output_parsers.format_instructions.STRUCTURED_FORMAT_INSTRUCTIONS`
- `langchain_classic.output_parsers.format_instructions.STRUCTURED_FORMAT_SIMPLE_INSTRUCTIONS`
- `langchain_core.output_parsers.BaseOutputParser`
- `langchain_core.output_parsers.json.parse_and_check_json_markdown`
- `pydantic.BaseModel`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/output_parsers/structured_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
