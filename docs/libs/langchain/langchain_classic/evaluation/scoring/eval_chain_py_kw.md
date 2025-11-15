# Keywords: libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py`.

---

### Classs

#### `LabeledScoreStringEvalChain`

- **Type**: class
- **Description**: A chain for scoring the output of a model on a scale of 1-10.

Attributes:
    output_parser (BaseOutputParser): The output parser for the chain.
- **Line**: 414
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:414](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Methods**: `requires_reference`, `from_llm`

#### `ScoreStringEvalChain`

- **Type**: class
- **Description**: A chain for scoring on a scale of 1-10 the output of a model.

Attributes:
    output_parser (BaseOutputParser): The output parser for the chain.

Example:
    >>> from langchain_openai import ChatOpe
- **Line**: 150
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:150](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Methods**: `is_lc_serializable`, `requires_reference`, `requires_input`, `evaluation_name`, `_skip_reference_warning`, `from_llm`, `_prepare_input`, `_prepare_output`, `_evaluate_strings`

#### `ScoreStringResultOutputParser`

- **Type**: class
- **Description**: A parser for the output of the ScoreStringEvalChain.

Attributes:
    _type: The type of the output parser.
- **Line**: 100
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:100](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Methods**: `_type`, `parse`

### Functions

#### `_evaluate_strings`

- **Type**: function
- **Description**: Score the output string.

Args:
    prediction: The output string from the first model.
    input: The input or task string.
    callbacks: The callbacks to use.
    tags: Optional tags to use.
    me
- **Line**: 332
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:332](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `self`

#### `_prepare_input`

- **Type**: function
- **Description**: Prepare the input for the chain.

Args:
    prediction: The output string from the first model.
    prediction_b: The output string from the second model.
    input_: The input or task string.
    ref
- **Line**: 296
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:296](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `self`, `prediction`, `input_`, `reference`

#### `_prepare_output`

- **Type**: function
- **Description**: Prepare the output.
- **Line**: 322
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:322](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `self`, `result`

#### `_skip_reference_warning`

- **Type**: function
- **Description**: Return the warning to show when reference is ignored.

Returns:
    The warning to show when reference is ignored.
- **Line**: 226
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:226](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `self`

#### `_type`

- **Type**: function
- **Description**: Return the type of the output parser.

Returns:
    The type of the output parser.
- **Line**: 109
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:109](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `self`

#### `evaluation_name`

- **Type**: function
- **Description**: Get the name of the evaluation.

Returns:
-------
str
    The name of the evaluation.
- **Line**: 215
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:215](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Initialize the LabeledScoreStringEvalChain from an LLM.

Args:
    llm: The LLM to use.
    prompt: The prompt to use.
    criteria: The criteria to use.
    normalize_by: The value to normalize the s
- **Line**: 433
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:433](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `cls`, `llm`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Function: is_lc_serializable
- **Line**: 191
- **Reference**: [libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py:191](../libs/langchain/langchain_classic/evaluation/scoring/eval_chain_docs.md)
- **Arguments**: `cls`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.constitutional_ai.models.ConstitutionalPrinciple`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.constitutional_ai.models.ConstitutionalPrinciple

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.evaluation.criteria.eval_chain.CRITERIA_TYPE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.criteria.eval_chain.CRITERIA_TYPE

#### `langchain_classic.evaluation.criteria.eval_chain.Criteria`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.criteria.eval_chain.Criteria

#### `langchain_classic.evaluation.schema.LLMEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.LLMEvalChain

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_classic.evaluation.scoring.prompt.CRITERIA_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.scoring.prompt.CRITERIA_INSTRUCTIONS

#### `langchain_classic.evaluation.scoring.prompt.DEFAULT_CRITERIA`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.scoring.prompt.DEFAULT_CRITERIA

#### `langchain_classic.evaluation.scoring.prompt.SCORING_TEMPLATE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.scoring.prompt.SCORING_TEMPLATE

#### `langchain_classic.evaluation.scoring.prompt.SCORING_TEMPLATE_WITH_REFERENCE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.scoring.prompt.SCORING_TEMPLATE_WITH_REFERENCE

#### `langchain_classic.schema.RUN_KEY`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.schema.RUN_KEY

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `COHERENCE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `CONCISENESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `CONTROVERSIALITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `CORRECTNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `CREATIVITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `CRIMINALITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `ConstitutionalPrinciple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Criteria`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `DEPTH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `DETAIL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `EvaluatorType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `HARMFULNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `HELPFULNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `However`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `INSENSITIVITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `LLMEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `MALICIOUSNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `MISOGYNY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Performance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Prepare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `RELEVANCE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Resolve`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/scoring/eval_chain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
