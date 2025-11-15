# File Documentation: libs/langchain/langchain_classic/evaluation/comparison/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/evaluation/comparison/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,402 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/evaluation/comparison/__init__.py`.

## Original Source

```py
r"""Comparison evaluators.

This module contains evaluators for comparing the output of two models,
be they LLMs, Chains, or otherwise. This can be used for scoring
preferences, measuring similarity / semantic equivalence between outputs,
or any other comparison task.

Example:
    >>> from langchain_openai import ChatOpenAI
    >>> from langchain_classic.evaluation.comparison import PairwiseStringEvalChain
    >>> llm = ChatOpenAI(temperature=0)
    >>> chain = PairwiseStringEvalChain.from_llm(llm=llm)
    >>> result = chain.evaluate_string_pairs(
    ...     input = "What is the chemical formula for water?",
    ...     prediction = "H2O",
    ...     prediction_b = (
    ...        "The chemical formula for water is H2O, which means"
    ...        " there are two hydrogen atoms and one oxygen atom."
    ...     reference = "The chemical formula for water is H2O.",
    ... )
    >>> print(result)
    # {
    #    "value": "B",
    #    "comment": "Both responses accurately state"
    #       " that the chemical formula for water is H2O."
    #       " However, Response B provides additional information"
    # .     " by explaining what the formula means.\n[[B]]"
    # }
"""

from langchain_classic.evaluation.comparison.eval_chain import (
    LabeledPairwiseStringEvalChain,
    PairwiseStringEvalChain,
)

__all__ = ["LabeledPairwiseStringEvalChain", "PairwiseStringEvalChain"]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/evaluation/comparison/__init__.py`

This file contains 37 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.evaluation.comparison.eval_chain import (`

## Related Files

- **Source**: [libs/langchain/langchain_classic/evaluation/comparison/__init__.py](../../../../../libs/langchain/langchain_classic/evaluation/comparison/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

