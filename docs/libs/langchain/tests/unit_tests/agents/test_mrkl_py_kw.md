# Keywords: libs/langchain/tests/unit_tests/agents/test_mrkl.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/agents/test_mrkl.py`.

---

### Functions

#### `get_action_and_input`

- **Type**: function
- **Description**: Function: get_action_and_input
- **Line**: 15
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:15](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: `text`

#### `test_bad_action_input_line`

- **Type**: function
- **Description**: Test handling when no action input found.
- **Line**: 115
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:115](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_bad_action_line`

- **Type**: function
- **Description**: Test handling when no action found.
- **Line**: 123
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:123](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_from_chains`

- **Type**: function
- **Description**: Test initializing from chains.
- **Line**: 145
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:145](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_action_and_input`

- **Type**: function
- **Description**: Test getting an action from text.
- **Line**: 22
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:22](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_action_and_input_newline`

- **Type**: function
- **Description**: Test getting an action from text where Action Input is a code snippet.
- **Line**: 38
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:38](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_action_and_input_newline_after_keyword`

- **Type**: function
- **Description**: Test when there is a new line before the action.

Test getting an action and action input from the text
when there is a new line before the action
(after the keywords "Action:" and "Action Input:").
- **Line**: 49
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:49](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_action_and_input_sql_query`

- **Type**: function
- **Description**: Test when the LLM output is a well-formed SQL query.

Test getting the action and action input from the text
when the LLM output is a well formed SQL query.
- **Line**: 72
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:72](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_action_and_input_whitespace`

- **Type**: function
- **Description**: Test getting an action from text.
- **Line**: 30
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:30](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_final_answer`

- **Type**: function
- **Description**: Test getting final answer.
- **Line**: 91
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:91](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_final_answer_multiline`

- **Type**: function
- **Description**: Test getting final answer that is multiline.
- **Line**: 107
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:107](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_get_final_answer_new_line`

- **Type**: function
- **Description**: Test getting final answer.
- **Line**: 99
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:99](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

#### `test_valid_action_and_answer_raises_exception`

- **Type**: function
- **Description**: Test handling when both an action and answer are found.
- **Line**: 131
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_mrkl.py:131](../libs/langchain/tests/unit_tests/agents/test_mrkl_docs.md)
- **Arguments**: 

### Imports

#### `langchain_classic.agents.mrkl.base.ZeroShotAgent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.base.ZeroShotAgent

#### `langchain_classic.agents.mrkl.output_parser.MRKLOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.output_parser.MRKLOutputParser

#### `langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS

#### `langchain_classic.agents.mrkl.prompt.PREFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.prompt.PREFIX

#### `langchain_classic.agents.mrkl.prompt.SUFFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.mrkl.prompt.SUFFIX

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.tools.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.Tool

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.llms.fake_llm.FakeLLM`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.llms.fake_llm.FakeLLM

### Identifiers

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `FROM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `FakeLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `GROUP`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `MRKL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `MRKLOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `PREFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `SELECT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `SUFFIX`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Terminal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `UserName`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `ZeroShotAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `action_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `bashrc`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `chain_configs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `directory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `e_info`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `every`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `expected_template`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `expected_tool_names`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `expected_tools_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py

#### `fake_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_mrkl.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
