# Documentation: libs/langchain/tests/unit_tests/agents/test_mrkl.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/agents/test_mrkl.py`
- **Type**: .py
- **Size**: 5948 bytes (5.81 KB)
- **Lines**: 165
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test MRKL functionality."""

import pytest
from langchain_core.agents import AgentAction
from langchain_core.exceptions import OutputParserException
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool

from langchain_classic.agents.mrkl.base import ZeroShotAgent
from langchain_classic.agents.mrkl.output_parser import MRKLOutputParser
from langchain_classic.agents.mrkl.prompt import FORMAT_INSTRUCTIONS, PREFIX, SUFFIX
from tests.unit_tests.llms.fake_llm import FakeLLM


def get_action_and_input(text: str) -> tuple[str, str]:
    output = MRKLOutputParser().parse(text)
    if isinstance(output, AgentAction):
        return output.tool, str(output.tool_input)
    return "Final Answer", output.return_values["output"]


def test_get_action_and_input() -> None:
    """Test getting an action from text."""
    llm_output = "Thought: I need to search for NBA\nAction: Search\nAction Input: NBA"
    action, action_input = get_action_and_input(llm_output)
    assert action == "Search"
    assert action_input == "NBA"


def test_get_action_and_input_whitespace() -> None:
    """Test getting an action from text."""
    llm_output = "Thought: I need to search for NBA\nAction: Search \nAction Input: NBA"
    action, action_input = get_action_and_input(llm_output)
    assert action == "Search"
    assert action_input == "NBA"


def test_get_action_and_input_newline() -> None:
    """Test getting an action from text where Action Input is a code snippet."""
    llm_output = (
        "Now I need to write a unittest for the function.\n\n"
        "Action: Python\nAction Input:\n```\nimport unittest\n\nunittest.main()\n```"
    )
    action, action_input = get_action_and_input(llm_output)
    assert action == "Python"
    assert action_input == "```\nimport unittest\n\nunittest.main()\n```"


def test_get_action_and_input_newline_after_keyword() -> None:
    """Test when there is a new line before the action.

    Test getting an action and action input from the text
    when there is a new line before the action
    (after the keywords "Action:" and "Action Input:").
    """
    llm_output = """
    I can use the `ls` command to list the contents of the directory \
    and `grep` to search for the specific file.

    Action:
    Terminal

    Action Input:
    ls -l ~/.bashrc.d/
    """

    action, action_input = get_action_and_input(llm_output)
    assert action == "Terminal"
    assert action_input == "ls -l ~/.bashrc.d/\n"


def test_get_action_and_input_sql_query() -> None:
    """Test when the LLM output is a well-formed SQL query.

    Test getting the action and action input from the text
    when the LLM output is a well formed SQL query.
    """
    llm_output = """
    I should query for the largest single shift payment for every unique user.
    Action: query_sql_db
    Action Input: \
    SELECT "UserName", MAX(totalpayment) FROM user_shifts GROUP BY "UserName" """
    action, action_input = get_action_and_input(llm_output)
    assert action == "query_sql_db"
    assert (
        action_input
        == 'SELECT "UserName", MAX(totalpayment) FROM user_shifts GROUP BY "UserName"'
    )


def test_get_final_answer() -> None:
    """Test getting final answer."""
    llm_output = "Thought: I can now answer the question\nFinal Answer: 1994"
    action, action_input = get_action_and_input(llm_output)
    assert action == "Final Answer"
    assert action_input == "1994"


def test_get_final_answer_new_line() -> None:
    """Test getting final answer."""
    llm_output = "Thought: I can now answer the question\nFinal Answer:\n1994"
    action, action_input = get_action_and_input(llm_output)
    assert action == "Final Answer"
    assert action_input == "1994"


def test_get_final_answer_multiline() -> None:
    """Test getting final answer that is multiline."""
    llm_output = "Thought: I can now answer the question\nFinal Answer: 1994\n1993"
    action, action_input = get_action_and_input(llm_output)
    assert action == "Final Answer"
    assert action_input == "1994\n1993"


def test_bad_action_input_line() -> None:
    """Test handling when no action input found."""
    llm_output = "Thought: I need to search for NBA\nAction: Search\nThought: NBA"
    with pytest.raises(OutputParserException) as e_info:
        get_action_and_input(llm_output)
    assert e_info.value.observation is not None


def test_bad_action_line() -> None:
    """Test handling when no action found."""
    llm_output = "Thought: I need to search for NBA\nThought: Search\nAction Input: NBA"
    with pytest.raises(OutputParserException) as e_info:
        get_action_and_input(llm_output)
    assert e_info.value.observation is not None


def test_valid_action_and_answer_raises_exception() -> None:
    """Test handling when both an action and answer are found."""
    llm_output = (
        "Thought: I need to search for NBA\n"
        "Action: Search\n"
        "Action Input: NBA\n"
        "Observation: founded in 1994\n"
        "Thought: I can now answer the question\n"
        "Final Answer: 1994"
    )
    with pytest.raises(OutputParserException):
        get_action_and_input(llm_output)


def test_from_chains() -> None:
    """Test initializing from chains."""
    chain_configs = [
        Tool(name="foo", func=lambda _x: "foo", description="foobar1"),
        Tool(name="bar", func=lambda _x: "bar", description="foobar2"),
    ]
    agent = ZeroShotAgent.from_llm_and_tools(FakeLLM(), chain_configs)
    expected_tools_prompt = "foo(_x) - foobar1\nbar(_x) - foobar2"
    expected_tool_names = "foo, bar"
    expected_template = "\n\n".join(
        [
            PREFIX,
            expected_tools_prompt,
            FORMAT_INSTRUCTIONS.format(tool_names=expected_tool_names),
            SUFFIX,
        ],
    )
    prompt = agent.llm_chain.prompt
    assert isinstance(prompt, PromptTemplate)
    assert prompt.template == expected_template

```

---

## High-Level Overview

**Module Description:**
Test MRKL functionality.

**Summary:**
- **Imports**: 11 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 13 function definitions

---

## Detailed Walkthrough

### Functions

#### `get_action_and_input(text)` (line 15)

#### `test_get_action_and_input()` (line 22)

Test getting an action from text.

#### `test_get_action_and_input_whitespace()` (line 30)

Test getting an action from text.

#### `test_get_action_and_input_newline()` (line 38)

Test getting an action from text where Action Input is a code snippet.

#### `test_get_action_and_input_newline_after_keyword()` (line 49)

Test when there is a new line before the action.

Test getting an action and action input from the text
when there is a new line before the action
(after the keywords "Action:" and "Action Input:").

#### `test_get_action_and_input_sql_query()` (line 72)

Test when the LLM output is a well-formed SQL query.

Test getting the action and action input from the text
when the LLM output is a well formed SQL query.

#### `test_get_final_answer()` (line 91)

Test getting final answer.

#### `test_get_final_answer_new_line()` (line 99)

Test getting final answer.

#### `test_get_final_answer_multiline()` (line 107)

Test getting final answer that is multiline.

#### `test_bad_action_input_line()` (line 115)

Test handling when no action input found.

#### `test_bad_action_line()` (line 123)

Test handling when no action found.

#### `test_valid_action_and_answer_raises_exception()` (line 131)

Test handling when both an action and answer are found.

#### `test_from_chains()` (line 145)

Test initializing from chains.

### Dependencies

**Imported modules:**
- `langchain_classic.agents.mrkl.base.ZeroShotAgent`
- `langchain_classic.agents.mrkl.output_parser.MRKLOutputParser`
- `langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS`
- `langchain_classic.agents.mrkl.prompt.PREFIX`
- `langchain_classic.agents.mrkl.prompt.SUFFIX`
- `langchain_core.agents.AgentAction`
- `langchain_core.exceptions.OutputParserException`
- `langchain_core.prompts.PromptTemplate`
- `langchain_core.tools.Tool`
- `pytest`
- `tests.unit_tests.llms.fake_llm.FakeLLM`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/agents/test_mrkl.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
