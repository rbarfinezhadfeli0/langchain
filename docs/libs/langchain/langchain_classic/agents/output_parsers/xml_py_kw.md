# Keywords: libs/langchain/langchain_classic/agents/output_parsers/xml.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/output_parsers/xml.py`.

---

### Classs

#### `XMLAgentOutputParser`

- **Type**: class
- **Description**: Parses tool invocations and final answers from XML-formatted agent output.

This parser extracts structured information from XML tags to determine whether
an agent should perform a tool action or prov
- **Line**: 26
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/xml.py:26](../libs/langchain/langchain_classic/agents/output_parsers/xml_docs.md)
- **Methods**: `parse`, `get_format_instructions`, `_type`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 125
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/xml.py:125](../libs/langchain/langchain_classic/agents/output_parsers/xml_docs.md)
- **Arguments**: `self`

#### `_unescape`

- **Type**: function
- **Description**: Convert custom tag delimiters back into XML tags.
- **Line**: 11
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/xml.py:11](../libs/langchain/langchain_classic/agents/output_parsers/xml_docs.md)
- **Arguments**: `text`

#### `get_format_instructions`

- **Type**: function
- **Description**: Function: get_format_instructions
- **Line**: 121
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/xml.py:121](../libs/langchain/langchain_classic/agents/output_parsers/xml_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/xml.py:70](../libs/langchain/langchain_classic/agents/output_parsers/xml_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_classic.agents.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.AgentOutputParser

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Malformed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Match`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Minimal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Parses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Supports`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `Unescape`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `_escape`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `_tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `_tool_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `answers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `applied`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `built`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `characters`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `conflicts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `corresponding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `currently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `delimiters`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `determine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py

#### `doesn`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/xml.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
