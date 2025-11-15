# Documentation: fake_output_parser.py

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/fake_output_parser.py`
- **Type**: .py
- **Size**: 1330 bytes
- **Lines**: 41

## Original Source

```py
from langchain_classic.agents import AgentOutputParser
from langchain_core.agents import AgentAction, AgentFinish


def extract_action_details(text: str) -> tuple[str | None, str | None]:
    # Split the text into lines and strip whitespace
    lines = [line.strip() for line in text.strip().split("\n")]

    # Initialize variables to hold the extracted values
    action = None
    action_input = None

    # Iterate through the lines to find and extract the desired information
    for line in lines:
        if line.startswith("Action:"):
            action = line.split(":", 1)[1].strip()
        elif line.startswith("Action Input:"):
            action_input = line.split(":", 1)[1].strip()

    return action, action_input


class FakeOutputParser(AgentOutputParser):
    def parse(self, text: str) -> AgentAction | AgentFinish:
        action, input = extract_action_details(text)

        if action:
            log = f"\nInvoking: `{action}` with `{input}"

            return AgentAction(tool=action, tool_input=(input or ""), log=log)
        elif "Final Answer" in text:
            return AgentFinish({"output": text}, text)

        return AgentAction(
            "Intermediate Answer", "after_colon", "Final Answer: This should end"
        )

    @property
    def _type(self) -> str:
        return "self_ask"

```

## Overview

This is a Python source file: `fake_output_parser.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

## Detailed Analysis

### Classes

#### `FakeOutputParser`
- Inherits from: `AgentOutputParser`

### Functions

#### `extract_action_details(text: str)`
- Returns: `tuple[str | None, str | None]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_fake_output_parser.py` or `libs_partners_prompty_tests_unit_tests_fake_output_parser_test.py`
