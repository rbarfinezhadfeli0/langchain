# Documentation: multi_retrieval_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/router/multi_retrieval_prompt.py`
- **Type**: .py
- **Size**: 1079 bytes
- **Lines**: 31

## Original Source

```py
"""Prompt for the router chain in the multi-retrieval qa chain."""

MULTI_RETRIEVAL_ROUTER_TEMPLATE = """\
Given a query to a question answering system select the system best suited \
for the input. You will be given the names of the available systems and a description \
of what questions the system is best suited for. You may also revise the original \
input if you think that revising it will ultimately lead to a better response.

<< FORMATTING >>
Return a markdown code snippet with a JSON object formatted to look like:
```json
{{{{
    "destination": string \\ name of the question answering system to use or "DEFAULT"
    "next_inputs": string \\ a potentially modified version of the original input
}}}}
```

REMEMBER: "destination" MUST be one of the candidate prompt names specified below OR \
it can be "DEFAULT" if the input is not well suited for any of the candidate prompts.
REMEMBER: "next_inputs" can just be the original input if you don't think any \
modifications are needed.

<< CANDIDATE PROMPTS >>
{destinations}

<< INPUT >>
{{input}}

<< OUTPUT >>
"""

```

## Overview

This is a Python source file: `multi_retrieval_prompt.py`


### Module Documentation

Prompt for the router chain in the multi-retrieval qa chain.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_multi_retrieval_prompt.py` or `libs_langchain_langchain_classic_chains_router_multi_retrieval_prompt_test.py`
