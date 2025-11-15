# Keywords: libs/langchain/langchain_classic/evaluation/loading.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/loading.py`.

---

### Functions

#### `load_dataset`

- **Type**: function
- **Description**: Load a dataset from the [LangChainDatasets on HuggingFace](https://huggingface.co/LangChainDatasets).

Args:
    uri: The uri of the dataset to load.

Returns:
    A list of dictionaries, each represe
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/evaluation/loading.py:52](../libs/langchain/langchain_classic/evaluation/loading_docs.md)
- **Arguments**: `uri`

#### `load_evaluator`

- **Type**: function
- **Description**: Load the requested evaluation chain specified by a string.

Parameters
----------
evaluator : EvaluatorType
    The type of evaluator to load.
llm : BaseLanguageModel, optional
    The language model 
- **Line**: 115
- **Reference**: [libs/langchain/langchain_classic/evaluation/loading.py:115](../libs/langchain/langchain_classic/evaluation/loading_docs.md)
- **Arguments**: `evaluator`

#### `load_evaluators`

- **Type**: function
- **Description**: Load evaluators specified by a list of evaluator types.

Parameters
----------
evaluators : Sequence[EvaluatorType]
    The list of evaluator types to load.
llm : BaseLanguageModel, optional
    The l
- **Line**: 182
- **Reference**: [libs/langchain/langchain_classic/evaluation/loading.py:182](../libs/langchain/langchain_classic/evaluation/loading_docs.md)
- **Arguments**: `evaluators`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `datasets.load_dataset`

- **Type**: import
- **Description**: Imported module or function: datasets.load_dataset

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.evaluation.agents.trajectory_eval_chain.TrajectoryEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.agents.trajectory_eval_chain.TrajectoryEvalChain

#### `langchain_classic.evaluation.comparison.PairwiseStringEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.comparison.PairwiseStringEvalChain

#### `langchain_classic.evaluation.comparison.eval_chain.LabeledPairwiseStringEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.comparison.eval_chain.LabeledPairwiseStringEvalChain

#### `langchain_classic.evaluation.criteria.eval_chain.CriteriaEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.criteria.eval_chain.CriteriaEvalChain

#### `langchain_classic.evaluation.criteria.eval_chain.LabeledCriteriaEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.criteria.eval_chain.LabeledCriteriaEvalChain

#### `langchain_classic.evaluation.embedding_distance.base.EmbeddingDistanceEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.embedding_distance.base.EmbeddingDistanceEvalChain

#### `langchain_classic.evaluation.embedding_distance.base.PairwiseEmbeddingDistanceEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.embedding_distance.base.PairwiseEmbeddingDistanceEvalChain

#### `langchain_classic.evaluation.exact_match.base.ExactMatchStringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.exact_match.base.ExactMatchStringEvaluator

#### `langchain_classic.evaluation.parsing.base.JsonEqualityEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.parsing.base.JsonEqualityEvaluator

#### `langchain_classic.evaluation.parsing.base.JsonValidityEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.parsing.base.JsonValidityEvaluator

#### `langchain_classic.evaluation.parsing.json_distance.JsonEditDistanceEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.parsing.json_distance.JsonEditDistanceEvaluator

#### `langchain_classic.evaluation.parsing.json_schema.JsonSchemaEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.parsing.json_schema.JsonSchemaEvaluator

#### `langchain_classic.evaluation.qa.ContextQAEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.qa.ContextQAEvalChain

#### `langchain_classic.evaluation.qa.CotQAEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.qa.CotQAEvalChain

#### `langchain_classic.evaluation.qa.QAEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.qa.QAEvalChain

#### `langchain_classic.evaluation.regex_match.base.RegexMatchStringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.regex_match.base.RegexMatchStringEvaluator

#### `langchain_classic.evaluation.schema.EvaluatorType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.EvaluatorType

#### `langchain_classic.evaluation.schema.LLMEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.LLMEvalChain

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_classic.evaluation.scoring.eval_chain.LabeledScoreStringEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.scoring.eval_chain.LabeledScoreStringEvalChain

#### `langchain_classic.evaluation.scoring.eval_chain.ScoreStringEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.scoring.eval_chain.ScoreStringEvalChain

#### `langchain_classic.evaluation.string_distance.base.PairwiseStringDistanceEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.string_distance.base.PairwiseStringDistanceEvalChain

#### `langchain_classic.evaluation.string_distance.base.StringDistanceEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.string_distance.base.StringDistanceEvalChain

#### `langchain_community.chat_models.openai.ChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_community.chat_models.openai.ChatOpenAI

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_openai.ChatOpenAI`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.ChatOpenAI

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `CRITERIA`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `ContextQAEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `CotQAEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `CriteriaEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `EmbeddingDistanceEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Evaluation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `EvaluatorType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `ExactMatchStringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `HuggingFace`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `JsonEditDistanceEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `JsonEqualityEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `JsonSchemaEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `JsonValidityEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `LLMEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `LabeledCriteriaEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `LabeledPairwiseStringEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `LabeledScoreStringEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `LangChainDatasets`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Loading`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `PairwiseEmbeddingDistanceEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `PairwiseStringDistanceEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `PairwiseStringEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Parameters`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Prerequisites`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `QAEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `RegexMatchStringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `ScoreStringEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `StringDistanceEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `TrajectoryEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `Unknown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py

#### `additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/loading.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
