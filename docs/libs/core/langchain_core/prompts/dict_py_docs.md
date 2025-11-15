# Documentation: libs/core/langchain_core/prompts/dict.py

## File Metadata
- **Path**: `libs/core/langchain_core/prompts/dict.py`
- **Type**: .py
- **Size**: 4700 bytes (4.59 KB)
- **Lines**: 147
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Dict prompt template."""

import warnings
from functools import cached_property
from typing import Any, Literal

from typing_extensions import override

from langchain_core.load import dumpd
from langchain_core.prompts.string import (
    DEFAULT_FORMATTER_MAPPING,
    get_template_variables,
)
from langchain_core.runnables import RunnableConfig, RunnableSerializable
from langchain_core.runnables.config import ensure_config


class DictPromptTemplate(RunnableSerializable[dict, dict]):
    """Template represented by a dict.

    Recognizes variables in f-string or mustache formatted string dict values. Does NOT
    recognize variables in dict keys. Applies recursively.
    """

    template: dict[str, Any]
    template_format: Literal["f-string", "mustache"]

    @property
    def input_variables(self) -> list[str]:
        """Template input variables."""
        return _get_input_variables(self.template, self.template_format)

    def format(self, **kwargs: Any) -> dict[str, Any]:
        """Format the prompt with the inputs.

        Returns:
            A formatted dict.
        """
        return _insert_input_variables(self.template, kwargs, self.template_format)

    async def aformat(self, **kwargs: Any) -> dict[str, Any]:
        """Format the prompt with the inputs.

        Returns:
            A formatted dict.
        """
        return self.format(**kwargs)

    @override
    def invoke(
        self, input: dict, config: RunnableConfig | None = None, **kwargs: Any
    ) -> dict:
        return self._call_with_config(
            lambda x: self.format(**x),
            input,
            ensure_config(config),
            run_type="prompt",
            serialized=self._serialized,
            **kwargs,
        )

    @property
    def _prompt_type(self) -> str:
        return "dict-prompt"

    @cached_property
    def _serialized(self) -> dict[str, Any]:
        return dumpd(self)

    @classmethod
    def is_lc_serializable(cls) -> bool:
        """Return `True` as this class is serializable."""
        return True

    @classmethod
    def get_lc_namespace(cls) -> list[str]:
        """Get the namespace of the LangChain object.

        Returns:
            `["langchain_core", "prompts", "dict"]`
        """
        return ["langchain_core", "prompts", "dict"]

    def pretty_repr(self, *, html: bool = False) -> str:
        """Human-readable representation.

        Args:
            html: Whether to format as HTML.

        Returns:
            Human-readable representation.
        """
        raise NotImplementedError


def _get_input_variables(
    template: dict, template_format: Literal["f-string", "mustache"]
) -> list[str]:
    input_variables = []
    for v in template.values():
        if isinstance(v, str):
            input_variables += get_template_variables(v, template_format)
        elif isinstance(v, dict):
            input_variables += _get_input_variables(v, template_format)
        elif isinstance(v, (list, tuple)):
            for x in v:
                if isinstance(x, str):
                    input_variables += get_template_variables(x, template_format)
                elif isinstance(x, dict):
                    input_variables += _get_input_variables(x, template_format)
    return list(set(input_variables))


def _insert_input_variables(
    template: dict[str, Any],
    inputs: dict[str, Any],
    template_format: Literal["f-string", "mustache"],
) -> dict[str, Any]:
    formatted = {}
    formatter = DEFAULT_FORMATTER_MAPPING[template_format]
    for k, v in template.items():
        if isinstance(v, str):
            formatted[k] = formatter(v, **inputs)
        elif isinstance(v, dict):
            if k == "image_url" and "path" in v:
                msg = (
                    "Specifying image inputs via file path in environments with "
                    "user-input paths is a security vulnerability. Out of an abundance "
                    "of caution, the utility has been removed to prevent possible "
                    "misuse."
                )
                warnings.warn(msg, stacklevel=2)
            formatted[k] = _insert_input_variables(v, inputs, template_format)
        elif isinstance(v, (list, tuple)):
            formatted_v = []
            for x in v:
                if isinstance(x, str):
                    formatted_v.append(formatter(x, **inputs))
                elif isinstance(x, dict):
                    formatted_v.append(
                        _insert_input_variables(x, inputs, template_format)
                    )
            formatted[k] = type(v)(formatted_v)
        else:
            formatted[k] = v
    return formatted

```

---

## High-Level Overview

**Module Description:**
Dict prompt template.

**Summary:**
- **Imports**: 11 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 10 function definitions

---

## Detailed Walkthrough

### Classes

#### `DictPromptTemplate` (line 18)

Template represented by a dict.

Recognizes variables in f-string or mustache formatted string dict values. Does NOT
recognize variables in dict keys. Applies recursively.

**Methods**: `input_variables`, `format`, `invoke`, `_prompt_type`, `_serialized`, `is_lc_serializable`, `get_lc_namespace`, `pretty_repr`

### Functions

#### `_get_input_variables(template, template_format)` (line 96)

#### `_insert_input_variables(template, inputs, template_format)` (line 114)

#### `input_variables(self)` (line 29)

Template input variables.

#### `format(self)` (line 33)

Format the prompt with the inputs.

Returns:
    A formatted dict.

#### `invoke(self, input, config)` (line 50)

#### `_prompt_type(self)` (line 63)

#### `_serialized(self)` (line 67)

#### `is_lc_serializable(cls)` (line 71)

Return `True` as this class is serializable.

#### `get_lc_namespace(cls)` (line 76)

Get the namespace of the LangChain object.

Returns:
    `["langchain_core", "prompts", "dict"]`

#### `pretty_repr(self)` (line 84)

Human-readable representation.

Args:
    html: Whether to format as HTML.

Returns:
    Human-readable representation.

### Dependencies

**Imported modules:**
- `functools.cached_property`
- `langchain_core.load.dumpd`
- `langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING`
- `langchain_core.prompts.string.get_template_variables`
- `langchain_core.runnables.RunnableConfig`
- `langchain_core.runnables.RunnableSerializable`
- `langchain_core.runnables.config.ensure_config`
- `typing.Any`
- `typing.Literal`
- `typing_extensions.override`
- `warnings`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/core/langchain_core/prompts/dict_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
