# Documentation: libs/langchain/langchain_classic/evaluation/exact_match/base.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/evaluation/exact_match/base.py`
- **Type**: .py
- **Size**: 3058 bytes (2.99 KB)
- **Lines**: 102
- **Last Modified**: 1763196664.0

---

## Original Source

```py
import string
from typing import Any

from typing_extensions import override

from langchain_classic.evaluation.schema import StringEvaluator


class ExactMatchStringEvaluator(StringEvaluator):
    """Compute an exact match between the prediction and the reference.

    Examples:
    ----------
    >>> evaluator = ExactMatchChain()
    >>> evaluator.evaluate_strings(
            prediction="Mindy is the CTO",
            reference="Mindy is the CTO",
        )  # This will return {'score': 1.0}

    >>> evaluator.evaluate_strings(
            prediction="Mindy is the CTO",
            reference="Mindy is the CEO",
        )  # This will return {'score': 0.0}
    """

    def __init__(
        self,
        *,
        ignore_case: bool = False,
        ignore_punctuation: bool = False,
        ignore_numbers: bool = False,
        **_: Any,
    ):
        """Initialize the `ExactMatchStringEvaluator`.

        Args:
            ignore_case: Whether to ignore case when comparing strings.
            ignore_punctuation: Whether to ignore punctuation when comparing strings.
            ignore_numbers: Whether to ignore numbers when comparing strings.
        """
        super().__init__()
        self.ignore_case = ignore_case
        self.ignore_punctuation = ignore_punctuation
        self.ignore_numbers = ignore_numbers

    @property
    def requires_input(self) -> bool:
        """This evaluator does not require input."""
        return False

    @property
    def requires_reference(self) -> bool:
        """This evaluator requires a reference."""
        return True

    @property
    def input_keys(self) -> list[str]:
        """Get the input keys.

        Returns:
            The input keys.
        """
        return ["reference", "prediction"]

    @property
    def evaluation_name(self) -> str:
        """Get the evaluation name.

        Returns:
            The evaluation name.
        """
        return "exact_match"

    @override
    def _evaluate_strings(  # type: ignore[override]
        self,
        *,
        prediction: str,
        reference: str,
        **kwargs: Any,
    ) -> dict:
        """Evaluate the exact match between the prediction and the reference.

        Args:
            prediction: The prediction string.
            reference: The reference string.
            **kwargs: Additional keyword arguments (not used).

        Returns:
            The evaluation results containing the score.
        """
        if self.ignore_case:
            prediction = prediction.lower()
            reference = reference.lower()
        if self.ignore_punctuation:
            prediction = prediction.translate(str.maketrans("", "", string.punctuation))
            reference = reference.translate(str.maketrans("", "", string.punctuation))
        if self.ignore_numbers:
            prediction = prediction.translate(str.maketrans("", "", string.digits))
            reference = reference.translate(str.maketrans("", "", string.digits))
        return {"score": int(prediction == reference)}

```

---

## High-Level Overview

**Module Description:**
Compute an exact match between the prediction and the reference.

    Examples:
    ----------
    >>> evaluator = ExactMatchChain()
    >>> evaluator.evaluate_strings(
            prediction="Mindy is the CTO",
            reference="Mindy is the CTO",
        )  # This will return {'score': 1.0}

    >>> evaluator.evaluate_strings(
            prediction="Mindy is the CTO",
            reference="Mindy is the CEO",
        )  # This will return {'score': 0.0}
    

**Summary:**
- **Imports**: 4 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 6 function definitions

---

## Detailed Walkthrough

### Classes

#### `ExactMatchStringEvaluator` (line 9)

Compute an exact match between the prediction and the reference.

Examples:
----------
>>> evaluator = ExactMatchChain()
>>> evaluator.evaluate_strings(
        prediction="Mindy is the CTO",
        reference="Mindy is the CTO",
    )  # This will return {'score': 1.0}

>>> evaluator.evaluate_strings(
        prediction="Mindy is the CTO",
        reference="Mindy is the CEO",
    )  # This will return {'score': 0.0}

**Methods**: `__init__`, `requires_input`, `requires_reference`, `input_keys`, `evaluation_name`, `_evaluate_strings`

### Functions

#### `__init__(self)` (line 26)

Initialize the `ExactMatchStringEvaluator`.

Args:
    ignore_case: Whether to ignore case when comparing strings.
    ignore_punctuation: Whether to ignore punctuation when comparing strings.
    ignore_numbers: Whether to ignore numbers when comparing strings.

#### `requires_input(self)` (line 47)

This evaluator does not require input.

#### `requires_reference(self)` (line 52)

This evaluator requires a reference.

#### `input_keys(self)` (line 57)

Get the input keys.

Returns:
    The input keys.

#### `evaluation_name(self)` (line 66)

Get the evaluation name.

Returns:
    The evaluation name.

#### `_evaluate_strings(self)` (line 75)

Evaluate the exact match between the prediction and the reference.

Args:
    prediction: The prediction string.
    reference: The reference string.
    **kwargs: Additional keyword arguments (not used).

Returns:
    The evaluation results containing the score.

### Dependencies

**Imported modules:**
- `langchain_classic.evaluation.schema.StringEvaluator`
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

Look for tests in: `libs/langchain/langchain_classic/evaluation/exact_match/base_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
