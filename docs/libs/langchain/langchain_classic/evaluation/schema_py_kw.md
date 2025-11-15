# Keywords: libs/langchain/langchain_classic/evaluation/schema.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/schema.py`.

---

### Classs

#### `AgentTrajectoryEvaluator`

- **Type**: class
- **Description**: Interface for evaluating agent trajectories.
- **Line**: 383
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:383](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Methods**: `requires_input`, `_evaluate_agent_trajectory`, `evaluate_agent_trajectory`

#### `EvaluatorType`

- **Type**: class
- **Description**: The types of the evaluators.
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:21](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Methods**: 

#### `LLMEvalChain`

- **Type**: class
- **Description**: A base class for evaluators that use an LLM.
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:75](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Methods**: `from_llm`

#### `PairwiseStringEvaluator`

- **Type**: class
- **Description**: Compare the output of two models (or two outputs of the same model).
- **Line**: 265
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:265](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Methods**: `_evaluate_string_pairs`, `evaluate_string_pairs`

#### `StringEvaluator`

- **Type**: class
- **Description**: String evaluator interface.

Grade, tag, or otherwise evaluate predictions relative to their inputs
and/or reference labels.
- **Line**: 136
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:136](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Methods**: `evaluation_name`, `requires_reference`, `_evaluate_strings`, `evaluate_strings`

#### `_EvalArgsMixin`

- **Type**: class
- **Description**: Mixin for checking evaluation arguments.
- **Line**: 84
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:84](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Methods**: `requires_reference`, `requires_input`, `_skip_input_warning`, `_skip_reference_warning`, `_check_evaluation_args`

### Functions

#### `_check_evaluation_args`

- **Type**: function
- **Description**: Check if the evaluation arguments are valid.

Args:
    reference: The reference label.
    input_: The input string.

Raises:
    ValueError: If the evaluator requires an input string but none is pro
- **Line**: 109
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:109](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`, `reference`, `input_`

#### `_evaluate_agent_trajectory`

- **Type**: function
- **Description**: Evaluate a trajectory.

Args:
    prediction: The final predicted response.
    agent_trajectory:
        The intermediate steps forming the agent trajectory.
    input: The input to the agent.
    re
- **Line**: 392
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:392](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `_evaluate_string_pairs`

- **Type**: function
- **Description**: Evaluate the output string pairs.

Args:
    prediction: The output string from the first model.
    prediction_b: The output string from the second model.
    reference: The expected output / referen
- **Line**: 269
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:269](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `_evaluate_strings`

- **Type**: function
- **Description**: Evaluate Chain or LLM output, based on optional input and label.

Args:
    prediction: The LLM or chain prediction to evaluate.
    reference: The reference label to evaluate against.
    input: The 
- **Line**: 154
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:154](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `_skip_input_warning`

- **Type**: function
- **Description**: Warning to show when input is ignored.
- **Line**: 98
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:98](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `_skip_reference_warning`

- **Type**: function
- **Description**: Warning to show when reference is ignored.
- **Line**: 103
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:103](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `evaluate_agent_trajectory`

- **Type**: function
- **Description**: Evaluate a trajectory.

Args:
    prediction: The final predicted response.
    agent_trajectory:
        The intermediate steps forming the agent trajectory.
    input: The input to the agent.
    re
- **Line**: 447
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:447](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `evaluate_string_pairs`

- **Type**: function
- **Description**: Evaluate the output string pairs.

Args:
    prediction: The output string from the first model.
    prediction_b: The output string from the second model.
    reference: The expected output / referen
- **Line**: 322
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:322](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `evaluate_strings`

- **Type**: function
- **Description**: Evaluate Chain or LLM output, based on optional input and label.

Args:
    prediction: The LLM or chain prediction to evaluate.
    reference: The reference label to evaluate against.
    input: The 
- **Line**: 210
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:210](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `evaluation_name`

- **Type**: function
- **Description**: The name of the evaluation.
- **Line**: 144
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:144](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Create a new evaluator from an LLM.
- **Line**: 80
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:80](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `cls`, `llm`

#### `requires_input`

- **Type**: function
- **Description**: Whether this evaluator requires an input string.
- **Line**: 387
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:387](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

#### `requires_reference`

- **Type**: function
- **Description**: Whether this evaluator requires a reference label.
- **Line**: 149
- **Reference**: [libs/langchain/langchain_classic/evaluation/schema.py:149](../libs/langchain/langchain_classic/evaluation/schema_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.runnables.config.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.run_in_executor

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `CRITERIA`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Compare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Compute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Grade`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Interfaces`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Mixin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Warning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `_aevaluate_agent_trajectory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `_aevaluate_string_pairs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `_aevaluate_strings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `according`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `aevaluate_agent_trajectory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `aevaluate_string_pairs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `aevaluate_strings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `agent_trajectory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/schema.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
