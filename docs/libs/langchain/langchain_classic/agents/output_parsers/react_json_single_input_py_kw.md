# Keywords: libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py`.

---

### Classs

#### `ReActJsonSingleInputOutputParser`

- **Type**: class
- **Description**: Parses ReAct-style LLM calls that have a single tool input in json format.

Expects output to be in one of two formats.

If the output signals that an action should be taken,
should be in the below fo
- **Line**: 15
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py:15](../libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input_docs.md)
- **Methods**: `get_format_instructions`, `parse`, `_type`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 85
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py:85](../libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input_docs.md)
- **Arguments**: `self`

#### `get_format_instructions`

- **Type**: function
- **Description**: Function: get_format_instructions
- **Line**: 50
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py:50](../libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 54
- **Reference**: [libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py:54](../libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.chat.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.chat.prompt.FORMAT_INSTRUCTIONS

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

#### `re.Pattern`

- **Type**: import
- **Description**: Imported module or function: re.Pattern

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Expects`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Fast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Parses`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Parsing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Pattern`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `ReAct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Regex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `able`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `action_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `being`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `compile`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `degrees`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `fail`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `formats`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `group`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `includes_action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `includes_answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/output_parsers/react_json_single_input.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
