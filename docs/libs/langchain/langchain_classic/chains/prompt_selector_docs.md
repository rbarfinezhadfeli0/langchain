# Documentation: prompt_selector.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/prompt_selector.py`
- **Type**: .py
- **Size**: 2001 bytes
- **Lines**: 66

## Original Source

```py
from abc import ABC, abstractmethod
from collections.abc import Callable

from langchain_core.language_models import BaseLanguageModel
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.language_models.llms import BaseLLM
from langchain_core.prompts import BasePromptTemplate
from pydantic import BaseModel, Field


class BasePromptSelector(BaseModel, ABC):
    """Base class for prompt selectors."""

    @abstractmethod
    def get_prompt(self, llm: BaseLanguageModel) -> BasePromptTemplate:
        """Get default prompt for a language model."""


class ConditionalPromptSelector(BasePromptSelector):
    """Prompt collection that goes through conditionals."""

    default_prompt: BasePromptTemplate
    """Default prompt to use if no conditionals match."""
    conditionals: list[
        tuple[Callable[[BaseLanguageModel], bool], BasePromptTemplate]
    ] = Field(default_factory=list)
    """List of conditionals and prompts to use if the conditionals match."""

    def get_prompt(self, llm: BaseLanguageModel) -> BasePromptTemplate:
        """Get default prompt for a language model.

        Args:
            llm: Language model to get prompt for.

        Returns:
            Prompt to use for the language model.
        """
        for condition, prompt in self.conditionals:
            if condition(llm):
                return prompt
        return self.default_prompt


def is_llm(llm: BaseLanguageModel) -> bool:
    """Check if the language model is a LLM.

    Args:
        llm: Language model to check.

    Returns:
        `True` if the language model is a BaseLLM model, `False` otherwise.
    """
    return isinstance(llm, BaseLLM)


def is_chat_model(llm: BaseLanguageModel) -> bool:
    """Check if the language model is a chat model.

    Args:
        llm: Language model to check.

    Returns:
        `True` if the language model is a BaseChatModel model, `False` otherwise.
    """
    return isinstance(llm, BaseChatModel)

```

## Overview

This is a Python source file: `prompt_selector.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Base class for prompt selectors.

## Detailed Analysis

### Classes

#### `BasePromptSelector`
- Inherits from: `BaseModel, ABC`

#### `ConditionalPromptSelector`
- Inherits from: `BasePromptSelector`

### Functions

#### `is_llm(llm: BaseLanguageModel)`
- Returns: `bool`

#### `is_chat_model(llm: BaseLanguageModel)`
- Returns: `bool`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompt_selector.py` or `libs_langchain_langchain_classic_chains_prompt_selector_test.py`
