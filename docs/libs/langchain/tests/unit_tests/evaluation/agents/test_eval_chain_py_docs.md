# Documentation: libs/langchain/tests/unit_tests/evaluation/agents/test_eval_chain.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/evaluation/agents/test_eval_chain.py`
- **Type**: .py
- **Size**: 5961 bytes (5.82 KB)
- **Lines**: 199
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test agent trajectory evaluation chain."""

from typing import Any

import pytest
from langchain_core.agents import AgentAction
from langchain_core.callbacks.manager import CallbackManagerForLLMRun
from langchain_core.exceptions import OutputParserException
from langchain_core.messages import BaseMessage
from langchain_core.tools import tool
from pydantic import Field
from typing_extensions import override

from langchain_classic.evaluation.agents.trajectory_eval_chain import (
    TrajectoryEval,
    TrajectoryEvalChain,
    TrajectoryOutputParser,
)
from tests.unit_tests.llms.fake_chat_model import FakeChatModel


@pytest.fixture
def intermediate_steps() -> list[tuple[AgentAction, str]]:
    return [
        (
            AgentAction(
                tool="Foo",
                tool_input="Bar",
                log="Star date 2021-06-13: Foo received input: Bar",
            ),
            "Baz",
        ),
    ]


@tool
def foo(bar: str) -> str:
    """Foo."""
    return bar


class _FakeTrajectoryChatModel(FakeChatModel):
    queries: dict = Field(default_factory=dict)
    sequential_responses: bool | None = False
    response_index: int = 0

    @override
    def _call(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> str:
        if self.sequential_responses:
            response = self.queries[list(self.queries.keys())[self.response_index]]
            self.response_index = self.response_index + 1
            return response
        prompt = messages[0].content
        return self.queries[prompt]


def test_trajectory_output_parser_parse() -> None:
    trajectory_output_parser = TrajectoryOutputParser()
    text = """Judgment: Given the good reasoning in the final answer
but otherwise poor performance, we give the model a score of 2.

Score: 2"""
    got = trajectory_output_parser.parse(text)
    want = TrajectoryEval(
        score=0.25,
        reasoning="""Judgment: Given the good reasoning in the final answer
but otherwise poor performance, we give the model a score of 2.""",
    )

    assert got["score"] == want["score"]
    assert got["reasoning"] == want["reasoning"]

    with pytest.raises(OutputParserException):
        trajectory_output_parser.parse(
            """Judgment: Given the good reasoning in the final answer
but otherwise poor performance, we give the model a score of 2.""",
        )

    with pytest.raises(OutputParserException):
        trajectory_output_parser.parse(
            """Judgment: Given the good reasoning in the final answer
but otherwise poor performance, we give the model a score of 2.

Score: 9""",
        )

    with pytest.raises(OutputParserException):
        trajectory_output_parser.parse(
            """Judgment: Given the good reasoning in the final answer
but otherwise poor performance, we give the model a score of 2.

Score: 10""",
        )

    with pytest.raises(OutputParserException):
        trajectory_output_parser.parse(
            """Judgment: Given the good reasoning in the final answer
but otherwise poor performance, we give the model a score of 2.

Score: 0.1""",
        )

    with pytest.raises(OutputParserException):
        trajectory_output_parser.parse(
            """Judgment: Given the good reasoning in the final answer
but otherwise poor performance, we give the model a score of 2.

Score: One""",
        )


def test_trajectory_eval_chain(
    intermediate_steps: list[tuple[AgentAction, str]],
) -> None:
    llm = _FakeTrajectoryChatModel(
        queries={
            "a": "Trajectory good\nScore: 5",
            "b": "Trajectory not good\nScore: 1",
        },
        sequential_responses=True,
    )
    chain = TrajectoryEvalChain.from_llm(llm=llm, agent_tools=[foo])
    # Test when ref is not provided
    res = chain.evaluate_agent_trajectory(
        input="What is your favorite food?",
        agent_trajectory=intermediate_steps,
        prediction="I like pie.",
    )
    assert res["score"] == 1.0
    # Test when ref is provided
    res = chain.evaluate_agent_trajectory(
        input="What is your favorite food?",
        agent_trajectory=intermediate_steps,
        prediction="I like pie.",
        reference="Paris",
    )
    assert res["score"] == 0.0


def test_trajectory_eval_chain_no_tools(
    intermediate_steps: list[tuple[AgentAction, str]],
) -> None:
    llm = _FakeTrajectoryChatModel(
        queries={
            "a": "Trajectory good\nScore: 5",
            "b": "Trajectory not good\nScore: 1",
        },
        sequential_responses=True,
    )
    chain = TrajectoryEvalChain.from_llm(llm=llm)
    res = chain.evaluate_agent_trajectory(
        input="What is your favorite food?",
        agent_trajectory=intermediate_steps,
        prediction="I like pie.",
    )
    assert res["score"] == 1.0
    res = chain.evaluate_agent_trajectory(
        input="What is your favorite food?",
        agent_trajectory=intermediate_steps,
        prediction="I like pie.",
        reference="Paris",
    )
    assert res["score"] == 0.0


def test_old_api_works(intermediate_steps: list[tuple[AgentAction, str]]) -> None:
    llm = _FakeTrajectoryChatModel(
        queries={
            "a": "Trajectory good\nScore: 5",
            "b": "Trajectory not good\nScore: 1",
        },
        sequential_responses=True,
    )
    chain = TrajectoryEvalChain.from_llm(llm=llm)
    res = chain(
        {
            "question": "What is your favorite food?",
            "agent_trajectory": intermediate_steps,
            "answer": "I like pie.",
        },
    )
    assert res["score"] == 1.0

    res = chain(
        {
            "question": "What is your favorite food?",
            "agent_trajectory": intermediate_steps,
            "answer": "I like pie.",
            "reference": "Paris",
        },
    )
    assert res["score"] == 0.0

```

---

## High-Level Overview

**Module Description:**
Test agent trajectory evaluation chain.

**Summary:**
- **Imports**: 13 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 7 function definitions

---

## Detailed Walkthrough

### Classes

#### `_FakeTrajectoryChatModel` (line 42)

**Methods**: `_call`

### Functions

#### `intermediate_steps()` (line 23)

#### `foo(bar)` (line 37)

Foo.

#### `test_trajectory_output_parser_parse()` (line 63)

#### `test_trajectory_eval_chain(intermediate_steps)` (line 118)

#### `test_trajectory_eval_chain_no_tools(intermediate_steps)` (line 146)

#### `test_old_api_works(intermediate_steps)` (line 172)

#### `_call(self, messages, stop, run_manager)` (line 48)

### Dependencies

**Imported modules:**
- `langchain_classic.evaluation.agents.trajectory_eval_chain.TrajectoryEval`
- `langchain_classic.evaluation.agents.trajectory_eval_chain.TrajectoryEvalChain`
- `langchain_classic.evaluation.agents.trajectory_eval_chain.TrajectoryOutputParser`
- `langchain_core.agents.AgentAction`
- `langchain_core.callbacks.manager.CallbackManagerForLLMRun`
- `langchain_core.exceptions.OutputParserException`
- `langchain_core.messages.BaseMessage`
- `langchain_core.tools.tool`
- `pydantic.Field`
- `pytest`
- `tests.unit_tests.llms.fake_chat_model.FakeChatModel`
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

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/evaluation/agents/test_eval_chain.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
