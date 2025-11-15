# Keywords: libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py`.

---

### Classs

#### `Criteria`

- **Type**: class
- **Description**: A Criteria to evaluate.
- **Line**: 22
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:22](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Methods**: 

#### `CriteriaEvalChain`

- **Type**: class
- **Description**: LLM Chain for evaluating runs against criteria.

Parameters
----------
llm : BaseLanguageModel
    The language model to use for evaluation.
criteria : Union[Mapping[str, str]]
    The criteria or rub
- **Line**: 162
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:162](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Methods**: `is_lc_serializable`, `requires_reference`, `requires_input`, `evaluation_name`, `_skip_reference_warning`, `_resolve_prompt`, `resolve_criteria`, `from_llm`, `_get_eval_input`, `_prepare_output`

#### `CriteriaResultOutputParser`

- **Type**: class
- **Description**: A parser for the output of the CriteriaEvalChain.
- **Line**: 66
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:66](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Methods**: `_type`, `parse`

#### `LabeledCriteriaEvalChain`

- **Type**: class
- **Description**: Criteria evaluation chain that requires references.
- **Line**: 508
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:508](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Methods**: `is_lc_serializable`, `requires_reference`, `_resolve_prompt`, `from_llm`

### Functions

#### `_evaluate_strings`

- **Type**: function
- **Description**: Evaluate a prediction against the criteria.

Args:
    prediction: The predicted text to evaluate.
    reference: The reference text to compare against. This is required if
        `requires_reference
- **Line**: 404
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:404](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `self`

#### `_get_eval_input`

- **Type**: function
- **Description**: Get the evaluation input.
- **Line**: 381
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:381](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `self`, `prediction`, `reference`, `input_`

#### `_prepare_output`

- **Type**: function
- **Description**: Prepare the output.
- **Line**: 396
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:396](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `self`, `result`

#### `_resolve_prompt`

- **Type**: function
- **Description**: Function: _resolve_prompt
- **Line**: 522
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:522](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `cls`, `prompt`

#### `_skip_reference_warning`

- **Type**: function
- **Description**: Warning to show when reference is ignored.
- **Line**: 264
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:264](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `self`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:70](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `self`

#### `evaluation_name`

- **Type**: function
- **Description**: Get the name of the evaluation.

Returns:
-------
str
    The name of the evaluation.
- **Line**: 253
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:253](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Create a `LabeledCriteriaEvalChain` instance from an llm and criteria.

Parameters
----------
llm : BaseLanguageModel
    The language model to use for evaluation.
criteria : CRITERIA_TYPE - default=N
- **Line**: 537
- **Reference**: [libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py:537](../libs/langchain/langchain_classic/evaluation/criteria/eval_chain_docs.md)
- **Arguments**: `cls`, `llm`, `criteria`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `COHERENCE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `CONCISENESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `CONTROVERSIALITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `CORRECTNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `CREATIVITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `CRIMINALITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `ChatAnthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `ConstitutionalPrinciple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Correctness`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `DEPTH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `DETAIL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `HARMFULNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `HELPFULNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `IGNORECASE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `INSENSITIVITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Imagine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `LLMEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `MALICIOUSNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `MISOGYNY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/criteria/eval_chain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
