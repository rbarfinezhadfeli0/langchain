# File Documentation: libs/langchain/langchain_classic/evaluation/scoring/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/evaluation/scoring/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,112 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/evaluation/scoring/__init__.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/evaluation/scoring/__init__.py`

This file contains 32 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.evaluation.scoring.eval_chain import (`

## Related Files

- **Source**: [libs/langchain/langchain_classic/evaluation/scoring/__init__.py](../../../../../libs/langchain/langchain_classic/evaluation/scoring/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

