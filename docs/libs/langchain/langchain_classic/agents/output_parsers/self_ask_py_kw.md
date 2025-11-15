# Keywords: libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/output_parsers/self_ask.py`.

---

### Classs

#### `SelfAskOutputParser`

- **Type**: class
- **Description**: Parses self-ask style LLM calls.

Expects output to be in one of two formats.

If the output signals that an action should be taken,
should be in the below format. This will result in an AgentAction
b
- **Line**: 10
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/self_ask.py:10](../libs/langchain/langchain_classic/agents/output_parsers/self_ask_docs.md)
- **Methods**: `parse`, `_type`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/self_ask.py:51](../libs/langchain/langchain_classic/agents/output_parsers/self_ask_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/self_ask.py:39](../libs/langchain/langchain_classic/agents/output_parsers/self_ask_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Expects`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Follow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Followup`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Intermediate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Parses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `Thoughts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `after_colon`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `being`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `degrees`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `finish_string`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `follow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `followups`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `formats`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `last_line`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `raise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `returned`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `self_ask`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

#### `signals`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/self_ask.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
