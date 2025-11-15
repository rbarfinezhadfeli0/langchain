# Keywords: libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/smith/evaluation/runner_utils.py`.

---

### Classs

#### `ChatModelInput`

- **Type**: class
- **Description**: Input for a chat model.

Args:
    messages: List of chat messages.
- **Line**: 297
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:297](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Methods**: 

#### `EvalError`

- **Type**: class
- **Description**: Your architecture raised an error.
- **Line**: 152
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:152](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Methods**: `__init__`, `__getattr__`

#### `InputFormatError`

- **Type**: class
- **Description**: Raised when the input format is invalid.
- **Line**: 73
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:73](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Methods**: 

#### `TestResult`

- **Type**: class
- **Description**: A dictionary of the results of a single test run.
- **Line**: 80
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:80](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Methods**: `get_aggregate_feedback`, `to_dataframe`

#### `_DatasetRunContainer`

- **Type**: class
- **Description**: A container to help manage the state of a eval run.
- **Line**: 1098
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1098](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Methods**: `_merge_test_outputs`, `_run_batch_evaluators`, `_collect_metrics`, `_collect_test_results`, `finish`, `prepare`

#### `_RowResult`

- **Type**: class
- **Description**: A dictionary of the results for a single example row.
- **Line**: 1089
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1089](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Methods**: 

### Functions

#### `__getattr__`

- **Type**: function
- **Description**: Get an attribute from the `EvalError`.

Args:
    name: The name of the attribute to get.

Returns:
    The value of the attribute.

Raises:
    AttributeError: If the attribute does not exist.
- **Line**: 164
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:164](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `self`, `name`

#### `__init__`

- **Type**: function
- **Description**: Initialize the `EvalError` with an error and additional attributes.

Args:
    Error: The error that occurred.
    **kwargs: Additional attributes to include in the error.
- **Line**: 155
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:155](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `self`, `Error`

#### `_collect_metrics`

- **Type**: function
- **Description**: Function: _collect_metrics
- **Line**: 1155
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1155](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `self`

#### `_collect_test_results`

- **Type**: function
- **Description**: Function: _collect_test_results
- **Line**: 1184
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1184](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `self`, `batch_results`

#### `_construct_run_evaluator`

- **Type**: function
- **Description**: Function: _construct_run_evaluator
- **Line**: 547
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:547](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `eval_config`, `eval_llm`, `run_type`, `data_type`, `example_outputs`, `reference_key`, `input_key`, `prediction_key`

#### `_determine_input_key`

- **Type**: function
- **Description**: Function: _determine_input_key
- **Line**: 475
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:475](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `config`, `run_inputs`

#### `_determine_prediction_key`

- **Type**: function
- **Description**: Function: _determine_prediction_key
- **Line**: 502
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:502](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `config`, `run_outputs`

#### `_determine_reference_key`

- **Type**: function
- **Description**: Function: _determine_reference_key
- **Line**: 528
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:528](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `config`, `example_outputs`

#### `_display_aggregate_results`

- **Type**: function
- **Description**: Function: _display_aggregate_results
- **Line**: 1310
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1310](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `aggregate_results`

#### `_get_keys`

- **Type**: function
- **Description**: Function: _get_keys
- **Line**: 614
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:614](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `config`, `run_inputs`, `run_outputs`, `example_outputs`

#### `_get_messages`

- **Type**: function
- **Description**: Get Chat Messages from inputs.

Args:
    inputs: The input dictionary.

Returns:
    A list of chat messages.

Raises:
    InputFormatError: If the input format is invalid.
- **Line**: 307
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:307](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `inputs`

#### `_get_prompt`

- **Type**: function
- **Description**: Get prompt from inputs.

Args:
    inputs: The input dictionary.

Returns:
    A string prompt.

Raises:
    InputFormatError: If the input format is invalid.
- **Line**: 247
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:247](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `inputs`

#### `_is_jupyter_environment`

- **Type**: function
- **Description**: Function: _is_jupyter_environment
- **Line**: 1300
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1300](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: 

#### `_load_run_evaluators`

- **Type**: function
- **Description**: Load run evaluators from a configuration.

Args:
    config: Configuration for the run evaluators.
    run_type: The type of run.
    data_type: The type of dataset used in the run.
    example_output
- **Line**: 626
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:626](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `config`, `run_type`, `data_type`, `example_outputs`, `run_inputs`, `run_outputs`

#### `_merge_test_outputs`

- **Type**: function
- **Description**: Function: _merge_test_outputs
- **Line**: 1108
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1108](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `self`, `batch_results`, `all_eval_results`

#### `_prepare_eval_run`

- **Type**: function
- **Description**: Function: _prepare_eval_run
- **Line**: 1026
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1026](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `client`, `dataset_name`, `llm_or_chain_factory`, `project_name`, `project_metadata`, `tags`, `dataset_version`

#### `_run_batch_evaluators`

- **Type**: function
- **Description**: Function: _run_batch_evaluators
- **Line**: 1130
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:1130](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `self`, `runs`

#### `_run_chain`

- **Type**: function
- **Description**: Run a chain on inputs.
- **Line**: 933
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:933](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `chain`, `inputs`, `callbacks`

#### `_run_llm`

- **Type**: function
- **Description**: Run the language model on the example.

Args:
    llm: The language model to run.
    inputs: The input dictionary.
    callbacks: The callbacks to use during the run.
    tags: Optional tags to add t
- **Line**: 865
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:865](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `llm`, `inputs`, `callbacks`

#### `_run_llm_or_chain`

- **Type**: function
- **Description**: Run the Chain or language model synchronously.

Args:
    example: The example to run.
    config: The configuration for the run.
    llm_or_chain_factory: The Chain or language model constructor to r
- **Line**: 969
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:969](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `example`, `config`

#### `_setup_evaluation`

- **Type**: function
- **Description**: Configure the evaluators to run on the results of the chain.
- **Line**: 445
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:445](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `llm_or_chain_factory`, `examples`, `evaluation`, `data_type`

#### `_validate_example_inputs`

- **Type**: function
- **Description**: Validate that the example inputs are valid for the model.
- **Line**: 425
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:425](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `example`, `llm_or_chain_factory`, `input_mapper`

#### `_validate_example_inputs_for_chain`

- **Type**: function
- **Description**: Validate that the example inputs match the chain input keys.
- **Line**: 385
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:385](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `first_example`, `chain`, `input_mapper`

#### `_validate_example_inputs_for_language_model`

- **Type**: function
- **Description**: Function: _validate_example_inputs_for_language_model
- **Line**: 350
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:350](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `first_example`, `input_mapper`

#### `_wrap_in_chain_factory`

- **Type**: function
- **Description**: Wrap in a chain factory.

Forgive the user if they pass in a chain without memory instead of a chain
factory. It's a common mistake. Raise a more helpful error message as well.
- **Line**: 183
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/runner_utils.py:183](../libs/langchain/langchain_classic/smith/evaluation/runner_utils_docs.md)
- **Arguments**: `llm_or_chain_factory`, `dataset_name`

### Imports

#### `IPython.core.getipython.get_ipython`

- **Type**: import
- **Description**: Imported module or function: IPython.core.getipython.get_ipython

#### `IPython.display.HTML`

- **Type**: import
- **Description**: Imported module or function: IPython.display.HTML

#### `IPython.display.display`

- **Type**: import
- **Description**: Imported module or function: IPython.display.display

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Assume`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `BLE001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Batch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Closing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Configure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Correctness`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Criteria`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `DataFrame`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `DataType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Dataset`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Drop`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `EvalConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Evaluation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `EvaluationResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Evaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `EvaluatorCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `EvaluatorType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Experiment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `Forgive`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/runner_utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
