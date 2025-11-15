# Documentation: libs/langchain/langchain_classic/evaluation/qa/eval_chain.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/evaluation/qa/eval_chain.py`
- **Type**: .py
- **Size**: 10835 bytes (10.58 KB)
- **Lines**: 374
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""LLM Chains for evaluating question answering."""

from __future__ import annotations

import re
import string
from collections.abc import Sequence
from typing import Any

from langchain_core.callbacks import Callbacks
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import PromptTemplate
from pydantic import ConfigDict
from typing_extensions import override

from langchain_classic.chains.llm import LLMChain
from langchain_classic.evaluation.qa.eval_prompt import (
    CONTEXT_PROMPT,
    COT_PROMPT,
    PROMPT,
)
from langchain_classic.evaluation.schema import LLMEvalChain, StringEvaluator
from langchain_classic.schema import RUN_KEY


def _get_score(text: str) -> tuple[str, int] | None:
    match = re.search(r"grade:\s*(correct|incorrect)", text.strip(), re.IGNORECASE)
    if match:
        if match.group(1).upper() == "CORRECT":
            return "CORRECT", 1
        if match.group(1).upper() == "INCORRECT":
            return "INCORRECT", 0
    try:
        first_word = (
            text.strip().split()[0].translate(str.maketrans("", "", string.punctuation))
        )
        if first_word.upper() == "CORRECT":
            return "CORRECT", 1
        if first_word.upper() == "INCORRECT":
            return "INCORRECT", 0
        last_word = (
            text.strip()
            .split()[-1]
            .translate(str.maketrans("", "", string.punctuation))
        )
        if last_word.upper() == "CORRECT":
            return "CORRECT", 1
        if last_word.upper() == "INCORRECT":
            return "INCORRECT", 0
    except IndexError:
        pass
    return None


def _parse_string_eval_output(text: str) -> dict:
    """Parse the output text.

    Args:
        text: The output text to parse.

    Returns:
        The parsed output.
    """
    reasoning = text.strip()
    parsed_scores = _get_score(reasoning)
    if parsed_scores is None:
        value, score = None, None
    else:
        value, score = parsed_scores
    return {
        "reasoning": reasoning,
        "value": value,
        "score": score,
    }


class QAEvalChain(LLMChain, StringEvaluator, LLMEvalChain):
    """LLM Chain for evaluating question answering."""

    output_key: str = "results"

    model_config = ConfigDict(
        extra="ignore",
    )

    @classmethod
    @override
    def is_lc_serializable(cls) -> bool:
        return False

    @property
    @override
    def evaluation_name(self) -> str:
        return "correctness"

    @property
    @override
    def requires_reference(self) -> bool:
        return True

    @property
    @override
    def requires_input(self) -> bool:
        return True

    @classmethod
    def from_llm(
        cls,
        llm: BaseLanguageModel,
        prompt: PromptTemplate | None = None,
        **kwargs: Any,
    ) -> QAEvalChain:
        """Load QA Eval Chain from LLM.

        Args:
            llm: The base language model to use.
            prompt: A prompt template containing the input_variables:
                `'input'`, `'answer'` and `'result'` that will be used as the prompt
                for evaluation.

                Defaults to `PROMPT`.
            **kwargs: Additional keyword arguments.

        Returns:
            The loaded QA eval chain.
        """
        prompt = prompt or PROMPT
        expected_input_vars = {"query", "answer", "result"}
        if expected_input_vars != set(prompt.input_variables):
            msg = (
                f"Input variables should be {expected_input_vars}, "
                f"but got {prompt.input_variables}"
            )
            raise ValueError(msg)
        return cls(llm=llm, prompt=prompt, **kwargs)

    def evaluate(
        self,
        examples: Sequence[dict],
        predictions: Sequence[dict],
        question_key: str = "query",
        answer_key: str = "answer",
        prediction_key: str = "result",
        *,
        callbacks: Callbacks = None,
    ) -> list[dict]:
        """Evaluate question answering examples and predictions."""
        inputs = [
            {
                "query": example[question_key],
                "answer": example[answer_key],
                "result": predictions[i][prediction_key],
            }
            for i, example in enumerate(examples)
        ]

        return self.apply(inputs, callbacks=callbacks)

    def _prepare_output(self, result: dict) -> dict:
        parsed_result = _parse_string_eval_output(result[self.output_key])
        if RUN_KEY in result:
            parsed_result[RUN_KEY] = result[RUN_KEY]
        return parsed_result

    @override
    def _evaluate_strings(
        self,
        *,
        prediction: str,
        reference: str | None = None,
        input: str | None = None,
        callbacks: Callbacks = None,
        include_run_info: bool = False,
        **kwargs: Any,
    ) -> dict:
        """Evaluate Chain or LLM output, based on optional input and label.

        Args:
            prediction: The LLM or chain prediction to evaluate.
            reference: The reference label to evaluate against.
            input: The input to consider during evaluation
            callbacks: The callbacks to use for tracing.
            include_run_info: Whether to include run info in the returned results.
            **kwargs: Additional keyword arguments, including callbacks, tags, etc.

        Returns:
            The evaluation results containing the score or value.
        """
        result = self(
            {
                "query": input,
                "answer": reference,
                "result": prediction,
            },
            callbacks=callbacks,
            include_run_info=include_run_info,
        )
        return self._prepare_output(result)

    @override
    async def _aevaluate_strings(
        self,
        *,
        prediction: str,
        reference: str | None = None,
        input: str | None = None,
        callbacks: Callbacks = None,
        include_run_info: bool = False,
        **kwargs: Any,
    ) -> dict:
        result = await self.acall(
            inputs={"query": input, "answer": reference, "result": prediction},
            callbacks=callbacks,
            include_run_info=include_run_info,
        )
        return self._prepare_output(result)


class ContextQAEvalChain(LLMChain, StringEvaluator, LLMEvalChain):
    """LLM Chain for evaluating QA w/o GT based on context."""

    @classmethod
    @override
    def is_lc_serializable(cls) -> bool:
        return False

    @property
    def requires_reference(self) -> bool:
        """Whether the chain requires a reference string."""
        return True

    @property
    def requires_input(self) -> bool:
        """Whether the chain requires an input string."""
        return True

    model_config = ConfigDict(
        extra="ignore",
    )

    @classmethod
    def _validate_input_vars(cls, prompt: PromptTemplate) -> None:
        expected_input_vars = {"query", "context", "result"}
        if expected_input_vars != set(prompt.input_variables):
            msg = (
                f"Input variables should be {expected_input_vars}, "
                f"but got {prompt.input_variables}"
            )
            raise ValueError(msg)

    @property
    @override
    def evaluation_name(self) -> str:
        return "Contextual Accuracy"

    @classmethod
    def from_llm(
        cls,
        llm: BaseLanguageModel,
        prompt: PromptTemplate | None = None,
        **kwargs: Any,
    ) -> ContextQAEvalChain:
        """Load QA Eval Chain from LLM.

        Args:
            llm: The base language model to use.
            prompt: A prompt template containing the `input_variables`:
                `'query'`, `'context'` and `'result'` that will be used as the prompt
                for evaluation.

                Defaults to `PROMPT`.
            **kwargs: Additional keyword arguments.

        Returns:
            The loaded QA eval chain.
        """
        prompt = prompt or CONTEXT_PROMPT
        cls._validate_input_vars(prompt)
        return cls(llm=llm, prompt=prompt, **kwargs)

    def evaluate(
        self,
        examples: list[dict],
        predictions: list[dict],
        question_key: str = "query",
        context_key: str = "context",
        prediction_key: str = "result",
        *,
        callbacks: Callbacks = None,
    ) -> list[dict]:
        """Evaluate question answering examples and predictions."""
        inputs = [
            {
                "query": example[question_key],
                "context": example[context_key],
                "result": predictions[i][prediction_key],
            }
            for i, example in enumerate(examples)
        ]

        return self.apply(inputs, callbacks=callbacks)

    def _prepare_output(self, result: dict) -> dict:
        parsed_result = _parse_string_eval_output(result[self.output_key])
        if RUN_KEY in result:
            parsed_result[RUN_KEY] = result[RUN_KEY]
        return parsed_result

    @override
    def _evaluate_strings(
        self,
        *,
        prediction: str,
        reference: str | None = None,
        input: str | None = None,
        callbacks: Callbacks = None,
        include_run_info: bool = False,
        **kwargs: Any,
    ) -> dict:
        result = self(
            {
                "query": input,
                "context": reference,
                "result": prediction,
            },
            callbacks=callbacks,
            include_run_info=include_run_info,
        )
        return self._prepare_output(result)

    @override
    async def _aevaluate_strings(
        self,
        *,
        prediction: str,
        reference: str | None = None,
        input: str | None = None,
        callbacks: Callbacks = None,
        include_run_info: bool = False,
        **kwargs: Any,
    ) -> dict:
        result = await self.acall(
            inputs={"query": input, "context": reference, "result": prediction},
            callbacks=callbacks,
            include_run_info=include_run_info,
        )
        return self._prepare_output(result)


class CotQAEvalChain(ContextQAEvalChain):
    """LLM Chain for evaluating QA using chain of thought reasoning."""

    @classmethod
    @override
    def is_lc_serializable(cls) -> bool:
        return False

    @property
    @override
    def evaluation_name(self) -> str:
        return "COT Contextual Accuracy"

    @classmethod
    def from_llm(
        cls,
        llm: BaseLanguageModel,
        prompt: PromptTemplate | None = None,
        **kwargs: Any,
    ) -> CotQAEvalChain:
        """Load QA Eval Chain from LLM."""
        prompt = prompt or COT_PROMPT
        cls._validate_input_vars(prompt)
        return cls(llm=llm, prompt=prompt, **kwargs)

```

---

## High-Level Overview

**Module Description:**
LLM Chains for evaluating question answering.

**Summary:**
- **Imports**: 17 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 22 function definitions

---

## Detailed Walkthrough

### Classes

#### `QAEvalChain` (line 77)

LLM Chain for evaluating question answering.

**Methods**: `is_lc_serializable`, `evaluation_name`, `requires_reference`, `requires_input`, `from_llm`, `evaluate`, `_prepare_output`, `_evaluate_strings`

#### `ContextQAEvalChain` (line 219)

LLM Chain for evaluating QA w/o GT based on context.

**Methods**: `is_lc_serializable`, `requires_reference`, `requires_input`, `_validate_input_vars`, `evaluation_name`, `from_llm`, `evaluate`, `_prepare_output`, `_evaluate_strings`

#### `CotQAEvalChain` (line 350)

LLM Chain for evaluating QA using chain of thought reasoning.

**Methods**: `is_lc_serializable`, `evaluation_name`, `from_llm`

### Functions

#### `_get_score(text)` (line 26)

#### `_parse_string_eval_output(text)` (line 55)

Parse the output text.

Args:
    text: The output text to parse.

Returns:
    The parsed output.

#### `is_lc_serializable(cls)` (line 88)

#### `evaluation_name(self)` (line 93)

#### `requires_reference(self)` (line 98)

#### `requires_input(self)` (line 103)

#### `from_llm(cls, llm, prompt)` (line 107)

Load QA Eval Chain from LLM.

Args:
    llm: The base language model to use.
    prompt: A prompt template containing the input_variables:
        `'input'`, `'answer'` and `'result'` that will be used as the prompt
        for evaluation.

        Defaults to `PROMPT`.
    **kwargs: Additional keyword arguments.

Returns:
    The loaded QA eval chain.

#### `evaluate(self, examples, predictions, question_key, answer_key, prediction_key)` (line 137)

Evaluate question answering examples and predictions.

#### `_prepare_output(self, result)` (line 159)

#### `_evaluate_strings(self)` (line 166)

Evaluate Chain or LLM output, based on optional input and label.

Args:
    prediction: The LLM or chain prediction to evaluate.
    reference: The reference label to evaluate against.
    input: The input to consider during evaluation
    callbacks: The callbacks to use for tracing.
    include_run_info: Whether to include run info in the returned results.
    **kwargs: Additional keyword arguments, including callbacks, tags, etc.

Returns:
    The evaluation results containing the score or val

#### `is_lc_serializable(cls)` (line 224)

#### `requires_reference(self)` (line 228)

Whether the chain requires a reference string.

#### `requires_input(self)` (line 233)

Whether the chain requires an input string.

#### `_validate_input_vars(cls, prompt)` (line 242)

#### `evaluation_name(self)` (line 253)

#### `from_llm(cls, llm, prompt)` (line 257)

Load QA Eval Chain from LLM.

Args:
    llm: The base language model to use.
    prompt: A prompt template containing the `input_variables`:
        `'query'`, `'context'` and `'result'` that will be used as the prompt
        for evaluation.

        Defaults to `PROMPT`.
    **kwargs: Additional keyword arguments.

Returns:
    The loaded QA eval chain.

#### `evaluate(self, examples, predictions, question_key, context_key, prediction_key)` (line 281)

Evaluate question answering examples and predictions.

#### `_prepare_output(self, result)` (line 303)

#### `_evaluate_strings(self)` (line 310)

#### `is_lc_serializable(cls)` (line 355)

#### `evaluation_name(self)` (line 360)

#### `from_llm(cls, llm, prompt)` (line 364)

Load QA Eval Chain from LLM.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Sequence`
- `langchain_classic.chains.llm.LLMChain`
- `langchain_classic.evaluation.qa.eval_prompt.CONTEXT_PROMPT`
- `langchain_classic.evaluation.qa.eval_prompt.COT_PROMPT`
- `langchain_classic.evaluation.qa.eval_prompt.PROMPT`
- `langchain_classic.evaluation.schema.LLMEvalChain`
- `langchain_classic.evaluation.schema.StringEvaluator`
- `langchain_classic.schema.RUN_KEY`
- `langchain_core.callbacks.Callbacks`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.prompts.PromptTemplate`
- `pydantic.ConfigDict`
- `re`
- `string`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/evaluation/qa/eval_chain_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
