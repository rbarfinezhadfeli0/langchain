# Keywords: libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/structured_chat/output_parser.py`.

---

### Classs

#### `StructuredChatOutputParser`

- **Type**: class
- **Description**: Output parser for the structured chat agent.
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/output_parser.py:21](../libs/langchain/langchain_classic/agents/structured_chat/output_parser_docs.md)
- **Methods**: `get_format_instructions`, `parse`, `_type`

#### `StructuredChatOutputParserWithRetries`

- **Type**: class
- **Description**: Output parser with retries for the structured chat agent.
- **Line**: 62
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/output_parser.py:62](../libs/langchain/langchain_classic/agents/structured_chat/output_parser_docs.md)
- **Methods**: `get_format_instructions`, `parse`, `from_llm`, `_type`

### Functions

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 111
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/output_parser.py:111](../libs/langchain/langchain_classic/agents/structured_chat/output_parser_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Create a StructuredChatOutputParserWithRetries from a language model.

Args:
    llm: The language model to use.
    base_parser: An optional StructuredChatOutputParser to use.

Returns:
    An instan
- **Line**: 85
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/output_parser.py:85](../libs/langchain/langchain_classic/agents/structured_chat/output_parser_docs.md)
- **Arguments**: `cls`, `llm`, `base_parser`

#### `get_format_instructions`

- **Type**: function
- **Description**: Function: get_format_instructions
- **Line**: 71
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/output_parser.py:71](../libs/langchain/langchain_classic/agents/structured_chat/output_parser_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/agents/structured_chat/output_parser.py:75](../libs/langchain/langchain_classic/agents/structured_chat/output_parser_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.agents.agent.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.agent.AgentOutputParser

#### `langchain_classic.agents.structured_chat.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.structured_chat.prompt.FORMAT_INSTRUCTIONS

#### `langchain_classic.output_parsers.OutputFixingParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.output_parsers.OutputFixingParser

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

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

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `DOTALL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `OutputFixingParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Pattern`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Regex`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `action_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `action_match`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `base_parser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `compile`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `directive`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `emit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `fixing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `format_instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `formatting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `frequently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `group`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `ignores`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py

#### `instance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/structured_chat/output_parser.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
