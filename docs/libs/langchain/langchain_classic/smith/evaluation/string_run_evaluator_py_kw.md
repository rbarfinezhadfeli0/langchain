# Keywords: libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py`.

---

### Classs

#### `ChainStringRunMapper`

- **Type**: class
- **Description**: Extract items to evaluate from the run object from a chain.
- **Line**: 156
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:156](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Methods**: `_get_key`, `map`

#### `LLMStringRunMapper`

- **Type**: class
- **Description**: Extract items to evaluate from the run object.
- **Line**: 58
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:58](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Methods**: `serialize_chat_messages`, `serialize_inputs`, `serialize_outputs`, `map`

#### `StringExampleMapper`

- **Type**: class
- **Description**: Map an example, or row in the dataset, to the inputs of an evaluation.
- **Line**: 225
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:225](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Methods**: `output_keys`, `serialize_chat_messages`, `map`, `__call__`

#### `StringRunEvaluatorChain`

- **Type**: class
- **Description**: Evaluate Run and optional examples.
- **Line**: 275
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:275](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Methods**: `input_keys`, `output_keys`, `_prepare_input`, `_prepare_output`, `_call`, `_prepare_evaluator_output`, `evaluate_run`, `from_run_and_data_type`

#### `StringRunMapper`

- **Type**: class
- **Description**: Extract items to evaluate from the run object.
- **Line**: 38
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:38](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Methods**: `output_keys`, `map`, `__call__`

#### `ToolStringRunMapper`

- **Type**: class
- **Description**: Map an input to the tool.
- **Line**: 214
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:214](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Methods**: `map`

### Functions

#### `__call__`

- **Type**: function
- **Description**: Maps the Run and Example to a dictionary.
- **Line**: 267
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:267](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `example`

#### `_call`

- **Type**: function
- **Description**: Call the evaluation chain.
- **Line**: 327
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:327](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_get_key`

- **Type**: function
- **Description**: Function: _get_key
- **Line**: 168
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:168](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `source`, `key`, `which`

#### `_get_messages_from_run_dict`

- **Type**: function
- **Description**: Function: _get_messages_from_run_dict
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:29](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `messages`

#### `_prepare_evaluator_output`

- **Type**: function
- **Description**: Function: _prepare_evaluator_output
- **Line**: 359
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:359](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `output`

#### `_prepare_input`

- **Type**: function
- **Description**: Function: _prepare_input
- **Line**: 298
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:298](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `inputs`

#### `_prepare_output`

- **Type**: function
- **Description**: Function: _prepare_output
- **Line**: 316
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:316](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `output`

#### `evaluate_run`

- **Type**: function
- **Description**: Evaluate an example.
- **Line**: 366
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:366](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `run`, `example`, `evaluator_run_id`

#### `from_run_and_data_type`

- **Type**: function
- **Description**: Create a StringRunEvaluatorChain.

Create a StringRunEvaluatorChain from an evaluator and the run and dataset
types.

This method provides an easy way to instantiate a StringRunEvaluatorChain, by
taki
- **Line**: 406
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:406](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `cls`, `evaluator`, `run_type`, `data_type`, `input_key`, `prediction_key`, `reference_key`, `tags`

#### `input_keys`

- **Type**: function
- **Description**: Function: input_keys
- **Line**: 290
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:290](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`

#### `map`

- **Type**: function
- **Description**: Maps the Example, or dataset row to a dictionary.
- **Line**: 240
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py:240](../libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator_docs.md)
- **Arguments**: `self`, `example`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_classic.schema.RUN_KEY`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.schema.RUN_KEY

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.manager.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForChainRun

#### `langchain_core.load.dump.dumpd`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dump.dumpd

#### `langchain_core.load.load.load`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.load.load

#### `langchain_core.load.serializable.Serializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.serializable.Serializable

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.get_buffer_string`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.get_buffer_string

#### `langchain_core.messages.messages_from_dict`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.messages_from_dict

#### `langsmith.EvaluationResult`

- **Type**: import
- **Description**: Imported module or function: langsmith.EvaluationResult

#### `langsmith.RunEvaluator`

- **Type**: import
- **Description**: Imported module or function: langsmith.RunEvaluator

#### `langsmith.schemas.DataType`

- **Type**: import
- **Description**: Imported module or function: langsmith.schemas.DataType

#### `langsmith.schemas.Example`

- **Type**: import
- **Description**: Imported module or function: langsmith.schemas.Example

#### `langsmith.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langsmith.schemas.Run

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `Adjust`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Configure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `DataType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `EvaluationResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Evaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Hide`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Maps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `RunEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `RunMapper`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Runs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Serializable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Serialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Supported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `Whereas`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py

#### `_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/string_run_evaluator.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
