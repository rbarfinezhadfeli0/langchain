# Keywords: libs/langchain/langchain_classic/smith/evaluation/config.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/smith/evaluation/config.py`.

---

### Classs

#### `CoTQA`

- **Type**: class
- **Description**: Configuration for a context-based QA evaluator.

Attributes:
    prompt: The prompt template to use for generating the question.
    llm: The language model to use for the evaluation chain.
- **Line**: 201
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:201](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `ContextQA`

- **Type**: class
- **Description**: Configuration for a context-based QA evaluator.

Attributes:
    prompt: The prompt template to use for generating the question.
    llm: The language model to use for the evaluation chain.
- **Line**: 189
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:189](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `Criteria`

- **Type**: class
- **Description**: Configuration for a reference-free criteria evaluator.

Attributes:
    criteria: The criteria to evaluate.
    llm: The language model to use for the evaluation chain.
- **Line**: 123
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:123](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `EmbeddingDistance`

- **Type**: class
- **Description**: Configuration for an embedding distance evaluator.

Attributes:
    embeddings: The embeddings to use for computing the distance.
    distance_metric: The distance metric to use for computing the dist
- **Line**: 147
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:147](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `EvalConfig`

- **Type**: class
- **Description**: Configuration for a given run evaluator.

Attributes:
    evaluator_type: The type of evaluator to use.
- **Line**: 34
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:34](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: `get_kwargs`

#### `ExactMatch`

- **Type**: class
- **Description**: Configuration for an exact match string evaluator.

Attributes:
    ignore_case: Whether to ignore case when comparing strings.
    ignore_punctuation: Whether to ignore punctuation when comparing str
- **Line**: 223
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:223](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `JsonEqualityEvaluator`

- **Type**: class
- **Description**: Configuration for a json equality evaluator.
- **Line**: 218
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:218](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `JsonValidity`

- **Type**: class
- **Description**: Configuration for a json validity evaluator.
- **Line**: 213
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:213](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `LabeledCriteria`

- **Type**: class
- **Description**: Configuration for a labeled (with references) criteria evaluator.

Attributes:
    criteria: The criteria to evaluate.
    llm: The language model to use for the evaluation chain.
- **Line**: 135
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:135](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `LabeledScoreString`

- **Type**: class
- **Description**: Configuration for a labeled score string evaluator.
- **Line**: 270
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:270](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `QA`

- **Type**: class
- **Description**: Configuration for a QA evaluator.

Attributes:
    prompt: The prompt template to use for generating the question.
    llm: The language model to use for the evaluation chain.
- **Line**: 177
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:177](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `RegexMatch`

- **Type**: class
- **Description**: Configuration for a regex match string evaluator.

Attributes:
    flags: The flags to pass to the regex. Example: `re.IGNORECASE`.
- **Line**: 237
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:237](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `RunEvalConfig`

- **Type**: class
- **Description**: Configuration for a run evaluation.
- **Line**: 84
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:84](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `ScoreString`

- **Type**: class
- **Description**: Configuration for a score string evaluator.

This is like the criteria evaluator but it is configured by
default to return a score on the scale from 1-10.

It is recommended to normalize these scores

- **Line**: 247
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:247](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

#### `SingleKeyEvalConfig`

- **Type**: class
- **Description**: Configuration for a run evaluator that only requires a single key.
- **Line**: 57
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:57](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: `get_kwargs`

#### `StringDistance`

- **Type**: class
- **Description**: Configuration for a string distance evaluator.

Attributes:
    distance: The string distance metric to use (`damerau_levenshtein`,
        `levenshtein`, `jaro`, or `jaro_winkler`).
    normalize_sco
- **Line**: 163
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:163](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Methods**: 

### Functions

#### `get_kwargs`

- **Type**: function
- **Description**: Function: get_kwargs
- **Line**: 72
- **Reference**: [libs/langchain/langchain_classic/smith/evaluation/config.py:72](../libs/langchain/langchain_classic/smith/evaluation/config_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.evaluation.criteria.eval_chain.CRITERIA_TYPE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.criteria.eval_chain.CRITERIA_TYPE

#### `langchain_classic.evaluation.embedding_distance.base.EmbeddingDistance`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.embedding_distance.base.EmbeddingDistance

#### `langchain_classic.evaluation.schema.EvaluatorType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.EvaluatorType

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_classic.evaluation.string_distance.base.StringDistance`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.string_distance.base.StringDistance

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langsmith.RunEvaluator`

- **Type**: import
- **Description**: Imported module or function: langsmith.RunEvaluator

#### `langsmith.evaluation.evaluator.EvaluationResult`

- **Type**: import
- **Description**: Imported module or function: langsmith.evaluation.evaluator.EvaluationResult

#### `langsmith.evaluation.evaluator.EvaluationResults`

- **Type**: import
- **Description**: Imported module or function: langsmith.evaluation.evaluator.EvaluationResults

#### `langsmith.schemas.Example`

- **Type**: import
- **Description**: Imported module or function: langsmith.schemas.Example

#### `langsmith.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langsmith.schemas.Run

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

### Identifiers

#### `Applies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `CRITERIA`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Configurations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Damerau`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `EmbeddingDistanceEnum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `EvaluationResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `EvaluationResults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `EvaluatorType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Evaluators`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Filer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `IGNORECASE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Levenshtein`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `RunEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `StringDistanceEnum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `aggregate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `assigned`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `associated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `batch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `batch_evaluators`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/smith/evaluation/config.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
