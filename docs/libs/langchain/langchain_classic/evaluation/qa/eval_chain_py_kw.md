# Keywords: libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/qa/eval_chain.py`.

---

### Classs

#### `ContextQAEvalChain`

- **Type**: class
- **Description**: LLM Chain for evaluating QA w/o GT based on context.
- **Line**: 219
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:219](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Methods**: `is_lc_serializable`, `requires_reference`, `requires_input`, `_validate_input_vars`, `evaluation_name`, `from_llm`, `evaluate`, `_prepare_output`, `_evaluate_strings`

#### `CotQAEvalChain`

- **Type**: class
- **Description**: LLM Chain for evaluating QA using chain of thought reasoning.
- **Line**: 350
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:350](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Methods**: `is_lc_serializable`, `evaluation_name`, `from_llm`

#### `QAEvalChain`

- **Type**: class
- **Description**: LLM Chain for evaluating question answering.
- **Line**: 77
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:77](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Methods**: `is_lc_serializable`, `evaluation_name`, `requires_reference`, `requires_input`, `from_llm`, `evaluate`, `_prepare_output`, `_evaluate_strings`

### Functions

#### `_evaluate_strings`

- **Type**: function
- **Description**: Function: _evaluate_strings
- **Line**: 310
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:310](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `self`

#### `_get_score`

- **Type**: function
- **Description**: Function: _get_score
- **Line**: 26
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:26](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `text`

#### `_parse_string_eval_output`

- **Type**: function
- **Description**: Parse the output text.

Args:
    text: The output text to parse.

Returns:
    The parsed output.
- **Line**: 55
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:55](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `text`

#### `_prepare_output`

- **Type**: function
- **Description**: Function: _prepare_output
- **Line**: 303
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:303](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `self`, `result`

#### `_validate_input_vars`

- **Type**: function
- **Description**: Function: _validate_input_vars
- **Line**: 242
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:242](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `cls`, `prompt`

#### `evaluate`

- **Type**: function
- **Description**: Evaluate question answering examples and predictions.
- **Line**: 281
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:281](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `self`, `examples`, `predictions`, `question_key`, `context_key`, `prediction_key`

#### `evaluation_name`

- **Type**: function
- **Description**: Function: evaluation_name
- **Line**: 360
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:360](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Load QA Eval Chain from LLM.
- **Line**: 364
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:364](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `cls`, `llm`, `prompt`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Function: is_lc_serializable
- **Line**: 355
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:355](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `cls`

#### `requires_input`

- **Type**: function
- **Description**: Whether the chain requires an input string.
- **Line**: 233
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:233](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `self`

#### `requires_reference`

- **Type**: function
- **Description**: Whether the chain requires a reference string.
- **Line**: 228
- **Reference**: [libs/langchain/langchain_classic/evaluation/qa/eval_chain.py:228](../libs/langchain/langchain_classic/evaluation/qa/eval_chain_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.evaluation.qa.eval_prompt.CONTEXT_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.qa.eval_prompt.CONTEXT_PROMPT

#### `langchain_classic.evaluation.qa.eval_prompt.COT_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.qa.eval_prompt.COT_PROMPT

#### `langchain_classic.evaluation.qa.eval_prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.qa.eval_prompt.PROMPT

#### `langchain_classic.evaluation.schema.LLMEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.LLMEvalChain

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_classic.schema.RUN_KEY`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.schema.RUN_KEY

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `string`

- **Type**: import
- **Description**: Imported module or function: string

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Accuracy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `CORRECT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Contextual`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Eval`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `IGNORECASE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `INCORRECT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `IndexError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `LLMEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `_aevaluate_strings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `answer_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/qa/eval_chain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
