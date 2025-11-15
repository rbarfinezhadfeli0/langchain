# Keywords: libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py`.

---

### Classs

#### `LabeledPairwiseStringEvalChain`

- **Type**: class
- **Description**: Labeled Pairwise String Evaluation Chain.

A chain for comparing two outputs, such as the outputs
of two models, prompts, or outputs of a single model on similar inputs,
with labeled preferences.

Att
- **Line**: 411
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:411](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Methods**: `requires_reference`, `from_llm`

#### `PairwiseStringEvalChain`

- **Type**: class
- **Description**: Pairwise String Evaluation Chain.

A chain for comparing two outputs, such as the outputs
 of two models, prompts, or outputs of a single model on similar inputs.

Attributes:
    output_parser (BaseO
- **Line**: 156
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:156](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Methods**: `is_lc_serializable`, `requires_reference`, `requires_input`, `_skip_reference_warning`, `from_llm`, `_prepare_input`, `_prepare_output`, `_evaluate_string_pairs`

#### `PairwiseStringResultOutputParser`

- **Type**: class
- **Description**: A parser for the output of the PairwiseStringEvalChain.

Attributes:
    _type: The type of the output parser.
- **Line**: 99
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:99](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Methods**: `_type`, `parse`

### Functions

#### `_evaluate_string_pairs`

- **Type**: function
- **Description**: Evaluate whether output A is preferred to output B.

Args:
    prediction: The output string from the first model.
    prediction_b: The output string from the second model.
    input: The input or ta
- **Line**: 319
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:319](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Arguments**: `self`

#### `_prepare_input`

- **Type**: function
- **Description**: Prepare the input for the chain.

Args:
    prediction: The output string from the first model.
    prediction_b: The output string from the second model.
    input_: The input or task string.
    ref
- **Line**: 283
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:283](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Arguments**: `self`, `prediction`, `prediction_b`, `input_`, `reference`

#### `_prepare_output`

- **Type**: function
- **Description**: Prepare the output.
- **Line**: 311
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:311](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Arguments**: `self`, `result`

#### `_skip_reference_warning`

- **Type**: function
- **Description**: Return the warning to show when reference is ignored.

Returns:
    The warning to show when reference is ignored.
- **Line**: 226
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:226](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Arguments**: `self`

#### `_type`

- **Type**: function
- **Description**: Return the type of the output parser.

Returns:
    The type of the output parser.
- **Line**: 108
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:108](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Initialize the LabeledPairwiseStringEvalChain from an LLM.

Args:
    llm: The LLM to use.
    prompt: The prompt to use.
    criteria: The criteria to use.
    **kwargs: Additional keyword arguments.
- **Line**: 434
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:434](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
- **Arguments**: `cls`, `llm`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Function: is_lc_serializable
- **Line**: 198
- **Reference**: [libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py:198](../libs/langchain/langchain_classic/evaluation/comparison/eval_chain_docs.md)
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

#### `langchain_classic.evaluation.comparison.prompt.COMPARISON_TEMPLATE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.comparison.prompt.COMPARISON_TEMPLATE

#### `langchain_classic.evaluation.comparison.prompt.COMPARISON_TEMPLATE_WITH_REFERENCE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.comparison.prompt.COMPARISON_TEMPLATE_WITH_REFERENCE

#### `langchain_classic.evaluation.comparison.prompt.CRITERIA_INSTRUCTIONS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.comparison.prompt.CRITERIA_INSTRUCTIONS

#### `langchain_classic.evaluation.criteria.eval_chain.CRITERIA_TYPE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.criteria.eval_chain.CRITERIA_TYPE

#### `langchain_classic.evaluation.criteria.eval_chain.Criteria`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.criteria.eval_chain.Criteria

#### `langchain_classic.evaluation.schema.LLMEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.LLMEvalChain

#### `langchain_classic.evaluation.schema.PairwiseStringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.PairwiseStringEvaluator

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
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `COHERENCE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `CONCISENESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `CONTROVERSIALITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `CORRECTNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `CREATIVITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `CRIMINALITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `ConstitutionalPrinciple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Criteria`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `DEPTH`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `DETAIL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Evaluation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `EvaluatorType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `HARMFULNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `HELPFULNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `However`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `INSENSITIVITY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `LLMEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Labeled`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `MALICIOUSNESS`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `MISOGYNY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Pairwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `PairwiseStringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Performance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/comparison/eval_chain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
