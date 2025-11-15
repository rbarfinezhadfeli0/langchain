# Documentation: libs/langchain/langchain_classic/model_laboratory.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/model_laboratory.py`
- **Type**: .py
- **Size**: 4035 bytes (3.94 KB)
- **Lines**: 99
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Experiment with different models."""

from __future__ import annotations

from collections.abc import Sequence

from langchain_core.language_models.llms import BaseLLM
from langchain_core.prompts.prompt import PromptTemplate
from langchain_core.utils.input import get_color_mapping, print_text

from langchain_classic.chains.base import Chain
from langchain_classic.chains.llm import LLMChain


class ModelLaboratory:
    """A utility to experiment with and compare the performance of different models."""

    def __init__(self, chains: Sequence[Chain], names: list[str] | None = None):
        """Initialize the ModelLaboratory with chains to experiment with.

        Args:
            chains: A sequence of chains to experiment with.
                Each chain must have exactly one input and one output variable.
            names: Optional list of names corresponding to each chain.
                If provided, its length must match the number of chains.


        Raises:
            ValueError: If any chain is not an instance of `Chain`.
            ValueError: If a chain does not have exactly one input variable.
            ValueError: If a chain does not have exactly one output variable.
            ValueError: If the length of `names` does not match the number of chains.
        """
        for chain in chains:
            if not isinstance(chain, Chain):
                msg = (  # type: ignore[unreachable]
                    "ModelLaboratory should now be initialized with Chains. "
                    "If you want to initialize with LLMs, use the `from_llms` method "
                    "instead (`ModelLaboratory.from_llms(...)`)"
                )
                raise ValueError(msg)  # noqa: TRY004
            if len(chain.input_keys) != 1:
                msg = (
                    "Currently only support chains with one input variable, "
                    f"got {chain.input_keys}"
                )
                raise ValueError(msg)
            if len(chain.output_keys) != 1:
                msg = (
                    "Currently only support chains with one output variable, "
                    f"got {chain.output_keys}"
                )
        if names is not None and len(names) != len(chains):
            msg = "Length of chains does not match length of names."
            raise ValueError(msg)
        self.chains = chains
        chain_range = [str(i) for i in range(len(self.chains))]
        self.chain_colors = get_color_mapping(chain_range)
        self.names = names

    @classmethod
    def from_llms(
        cls,
        llms: list[BaseLLM],
        prompt: PromptTemplate | None = None,
    ) -> ModelLaboratory:
        """Initialize the ModelLaboratory with LLMs and an optional prompt.

        Args:
            llms: A list of LLMs to experiment with.
            prompt: An optional prompt to use with the LLMs.
                If provided, the prompt must contain exactly one input variable.

        Returns:
            An instance of `ModelLaboratory` initialized with LLMs.
        """
        if prompt is None:
            prompt = PromptTemplate(input_variables=["_input"], template="{_input}")
        chains = [LLMChain(llm=llm, prompt=prompt) for llm in llms]
        names = [str(llm) for llm in llms]
        return cls(chains, names=names)

    def compare(self, text: str) -> None:
        """Compare model outputs on an input text.

        If a prompt was provided with starting the laboratory, then this text will be
        fed into the prompt. If no prompt was provided, then the input text is the
        entire prompt.

        Args:
            text: input text to run all models on.
        """
        print(f"\033[1mInput:\033[0m\n{text}\n")  # noqa: T201
        for i, chain in enumerate(self.chains):
            name = self.names[i] if self.names is not None else str(chain)
            print_text(name, end="\n")
            output = chain.run(text)
            print_text(output, color=self.chain_colors[str(i)], end="\n\n")

```

---

## High-Level Overview

**Module Description:**
Experiment with different models.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Classes

#### `ModelLaboratory` (line 15)

A utility to experiment with and compare the performance of different models.

**Methods**: `__init__`, `from_llms`, `compare`

### Functions

#### `__init__(self, chains, names)` (line 18)

Initialize the ModelLaboratory with chains to experiment with.

Args:
    chains: A sequence of chains to experiment with.
        Each chain must have exactly one input and one output variable.
    names: Optional list of names corresponding to each chain.
        If provided, its length must match the number of chains.


Raises:
    ValueError: If any chain is not an instance of `Chain`.
    ValueError: If a chain does not have exactly one input variable.
    ValueError: If a chain does not ha

#### `from_llms(cls, llms, prompt)` (line 62)

Initialize the ModelLaboratory with LLMs and an optional prompt.

Args:
    llms: A list of LLMs to experiment with.
    prompt: An optional prompt to use with the LLMs.
        If provided, the prompt must contain exactly one input variable.

Returns:
    An instance of `ModelLaboratory` initialized with LLMs.

#### `compare(self, text)` (line 83)

Compare model outputs on an input text.

If a prompt was provided with starting the laboratory, then this text will be
fed into the prompt. If no prompt was provided, then the input text is the
entire prompt.

Args:
    text: input text to run all models on.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Sequence`
- `langchain_classic.chains.base.Chain`
- `langchain_classic.chains.llm.LLMChain`
- `langchain_core.language_models.llms.BaseLLM`
- `langchain_core.prompts.prompt.PromptTemplate`
- `langchain_core.utils.input.get_color_mapping`
- `langchain_core.utils.input.print_text`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/model_laboratory_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
