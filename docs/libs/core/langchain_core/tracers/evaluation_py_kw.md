# Keywords: libs/core/langchain_core/tracers/evaluation.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/evaluation.py`.

---

### Classs

#### `EvaluatorCallbackHandler`

- **Type**: class
- **Description**: Tracer that runs a run evaluator whenever a run is persisted.

Attributes:
    client : Client
        The LangSmith client instance used for evaluating the runs.
- **Line**: 37
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:37](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Methods**: `__init__`, `_evaluate_in_project`, `_select_eval_results`, `_log_evaluation_feedback`, `_persist_run`, `wait_for_futures`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create an EvaluatorCallbackHandler.

Args:
    evaluators : Sequence[RunEvaluator]
        The run evaluators to apply to all top level runs.
    client : LangSmith Client, optional
        The LangSm
- **Line**: 63
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:63](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Arguments**: `self`, `evaluators`, `client`, `example_id`, `skip_unfinished`, `project_name`, `max_concurrency`

#### `_evaluate_in_project`

- **Type**: function
- **Description**: Evaluate the run in the project.

Args:
    run: The run to be evaluated.
    evaluator: The evaluator to use for evaluating the run.
- **Line**: 113
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:113](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Arguments**: `self`, `run`, `evaluator`

#### `_log_evaluation_feedback`

- **Type**: function
- **Description**: Function: _log_evaluation_feedback
- **Line**: 173
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:173](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Arguments**: `self`, `evaluator_response`, `run`, `source_run_id`

#### `_persist_run`

- **Type**: function
- **Description**: Run the evaluator on the run.

Args:
    run: The run to be evaluated.
- **Line**: 200
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:200](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Arguments**: `self`, `run`

#### `_select_eval_results`

- **Type**: function
- **Description**: Function: _select_eval_results
- **Line**: 157
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:157](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Arguments**: `self`, `results`

#### `wait_for_all_evaluators`

- **Type**: function
- **Description**: Wait for all tracers to finish.
- **Line**: 30
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:30](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Arguments**: 

#### `wait_for_futures`

- **Type**: function
- **Description**: Wait for all futures to complete.
- **Line**: 219
- **Reference**: [libs/core/langchain_core/tracers/evaluation.py:219](../libs/core/langchain_core/tracers/evaluation_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `concurrent.futures.Future`

- **Type**: import
- **Description**: Imported module or function: concurrent.futures.Future

#### `concurrent.futures.ThreadPoolExecutor`

- **Type**: import
- **Description**: Imported module or function: concurrent.futures.ThreadPoolExecutor

#### `concurrent.futures.wait`

- **Type**: import
- **Description**: Imported module or function: concurrent.futures.wait

#### `langchain_core.tracers.base.BaseTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.base.BaseTracer

#### `langchain_core.tracers.context.tracing_v2_enabled`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.context.tracing_v2_enabled

#### `langchain_core.tracers.langchain`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.langchain

#### `langchain_core.tracers.langchain._get_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.langchain._get_executor

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `langsmith`

- **Type**: import
- **Description**: Imported module or function: langsmith

#### `langsmith.evaluation.evaluator.EvaluationResult`

- **Type**: import
- **Description**: Imported module or function: langsmith.evaluation.evaluator.EvaluationResult

#### `langsmith.evaluation.evaluator.EvaluationResults`

- **Type**: import
- **Description**: Imported module or function: langsmith.evaluation.evaluator.EvaluationResults

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `threading`

- **Type**: import
- **Description**: Imported module or function: threading

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

#### `weakref`

- **Type**: import
- **Description**: Imported module or function: weakref

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `EvaluationResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `EvaluationResults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `FeedbackSourceType`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Future`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `MODEL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `RunEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Skipping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `ThreadPoolExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Wait`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `WeakSet`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `_get_executor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `apply`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `associated`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `comment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py

#### `complete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/evaluation.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
