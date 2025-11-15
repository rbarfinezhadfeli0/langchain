# File Documentation: libs/langchain/langchain_classic/smith/evaluation/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/smith/evaluation/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 2,116 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/smith/evaluation/__init__.py`.

## Original Source

```py
"""LangSmith evaluation utilities.

This module provides utilities for evaluating Chains and other language model
applications using LangChain evaluators and LangSmith.

For more information on the LangSmith API, see the
[LangSmith API documentation](https://docs.langchain.com/langsmith/home).

**Example**

```python
from langsmith import Client
from langchain_openai import ChatOpenAI
from langchain_classic.chains import LLMChain
from langchain_classic.smith import EvaluatorType, RunEvalConfig, run_on_dataset


def construct_chain():
    model = ChatOpenAI(temperature=0)
    chain = LLMChain.from_string(model, "What's the answer to {your_input_key}")
    return chain


evaluation_config = RunEvalConfig(
    evaluators=[
        EvaluatorType.QA,  # "Correctness" against a reference answer
        EvaluatorType.EMBEDDING_DISTANCE,
        RunEvalConfig.Criteria("helpfulness"),
        RunEvalConfig.Criteria(
            {
                "fifth-grader-score": "Do you have to be smarter than a fifth "
                "grader to answer this question?"
            }
        ),
    ]
)

client = Client()
run_on_dataset(
    client, "<my_dataset_name>", construct_chain, evaluation=evaluation_config
)
```

**Attributes**

- `arun_on_dataset`: Asynchronous function to evaluate a chain or other LangChain
    component over a dataset.
- `run_on_dataset`: Function to evaluate a chain or other LangChain component over a
    dataset.
- `RunEvalConfig`: Class representing the configuration for running evaluation.
- `StringRunEvaluatorChain`: Class representing a string run evaluator chain.
- `InputFormatError`: Exception raised when the input format is incorrect.

"""

from langchain_classic.smith.evaluation.config import RunEvalConfig
from langchain_classic.smith.evaluation.runner_utils import (
    InputFormatError,
    arun_on_dataset,
    run_on_dataset,
)
from langchain_classic.smith.evaluation.string_run_evaluator import (
    StringRunEvaluatorChain,
)

__all__ = [
    "InputFormatError",
    "RunEvalConfig",
    "StringRunEvaluatorChain",
    "arun_on_dataset",
    "run_on_dataset",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/smith/evaluation/__init__.py`

This file contains 73 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langsmith import Client`
- `langchain_openai import ChatOpenAI`
- `langchain_classic.chains import LLMChain`
- `langchain_classic.smith import EvaluatorType, RunEvalConfig, run_on_dataset`
- `langchain_classic.smith.evaluation.config import RunEvalConfig`
- `langchain_classic.smith.evaluation.runner_utils import (`
- `langchain_classic.smith.evaluation.string_run_evaluator import (`

#### Functions

This file defines the following functions:

- `construct_chain()`

## Related Files

- **Source**: [libs/langchain/langchain_classic/smith/evaluation/__init__.py](../../../../../libs/langchain/langchain_classic/smith/evaluation/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

