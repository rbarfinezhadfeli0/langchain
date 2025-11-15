# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/evaluation/scoring/__init__.py`
- **Type**: .py
- **Size**: 1112 bytes
- **Lines**: 32

## Original Source

```py
"""Scoring evaluators.

This module contains evaluators for scoring on a 1-10 the output of models,
be they LLMs, Chains, or otherwise. This can be based on a variety of
criteria and or a reference answer.

Example:
    >>> from langchain_openai import ChatOpenAI
    >>> from langchain_classic.evaluation.scoring import ScoreStringEvalChain
    >>> model = ChatOpenAI(temperature=0, model_name="gpt-4")
    >>> chain = ScoreStringEvalChain.from_llm(llm=model)
    >>> result = chain.evaluate_strings(
    ...     input="What is the chemical formula for water?",
    ...     prediction="H2O",
    ...     reference="The chemical formula for water is H2O.",
    ... )
    >>> print(result)
    # {
    #    "score": 8,
    #    "comment": "The response accurately states "
    #    "that the chemical formula for water is H2O."
    #    "However, it does not provide an explanation of what the formula means."
    # }
"""

from langchain_classic.evaluation.scoring.eval_chain import (
    LabeledScoreStringEvalChain,
    ScoreStringEvalChain,
)

__all__ = ["LabeledScoreStringEvalChain", "ScoreStringEvalChain"]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Scoring evaluators.

This module contains evaluators for scoring on a 1-10 the output of models,
be they LLMs, Chains, or otherwise. This can be based on a variety of
criteria and or a reference answer.

Example:
    >>> from langchain_openai import ChatOpenAI
    >>> from langchain_classic.evaluation.scoring import ScoreStringEvalChain
    >>> model = ChatOpenAI(temperature=0, model_name="gpt-4")
    >>> chain = ScoreStringEvalChain.from_llm(llm=model)
    >>> result = chain.evaluate_strings(
    ...     input="What is the chemical formula for water?",
    ...     prediction="H2O",
    ...     reference="The chemical formula for water is H2O.",
    ... )
    >>> print(result)
    # {
    #    "score": 8,
    #    "comment": "The response accurately states "
    #    "that the chemical formula for water is H2O."
    #    "However, it does not provide an explanation of what the formula means."
    # }

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_evaluation_scoring___init___test.py`
