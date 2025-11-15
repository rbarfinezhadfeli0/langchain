# Keywords: libs/langchain/langchain_classic/agents/mrkl/output_parser.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/mrkl/output_parser.py`.

---

### Classs

#### `MRKLOutputParser`

- **Type**: class
- **Description**: MRKL Output parser for the chat agent.
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/output_parser.py:21](../libs/langchain/langchain_classic/agents/mrkl/output_parser_docs.md)
- **Methods**: `get_format_instructions`, `parse`, `_type`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 100
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/output_parser.py:100](../libs/langchain/langchain_classic/agents/mrkl/output_parser_docs.md)
- **Arguments**: `self`

#### `get_format_instructions`

- **Type**: function
- **Description**: Returns formatting instructions for the given output parser.
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/output_parser.py:27](../libs/langchain/langchain_classic/agents/mrkl/output_parser_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Parse the output from the agent into an AgentAction or AgentFinish object.

Args:
    text: The text to parse.

Returns:
    An AgentAction or AgentFinish object.

Raises:
    OutputParserException: I
- **Line**: 31
- **Reference**: [libs/langchain/langchain_classic/agents/mrkl/output_parser.py:31](../libs/langchain/langchain_classic/agents/mrkl/output_parser_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

### Identifiers

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `MRKL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Parsing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `SELECT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `action_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `action_match`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `chars`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `end_index`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `find`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `format_instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `formatting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `formed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py

#### `group`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/mrkl/output_parser.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
