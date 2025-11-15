# File Documentation: libs/langchain/langchain_classic/chains/prompt_selector.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/prompt_selector.py`
- **Filename**: `prompt_selector.py`
- **Extension**: `.py`
- **Size**: 2,001 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/prompt_selector.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/prompt_selector.py`

This file contains 66 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `abc import ABC, abstractmethod`
- `collections.abc import Callable`
- `langchain_core.language_models import BaseLanguageModel`
- `langchain_core.language_models.chat_models import BaseChatModel`
- `langchain_core.language_models.llms import BaseLLM`
- `langchain_core.prompts import BasePromptTemplate`
- `pydantic import BaseModel, Field`

#### Classes

This file defines the following classes:

- `BasePromptSelector`
- `ConditionalPromptSelector`

#### Functions

This file defines the following functions:

- `is_llm(llm: BaseLanguageModel)`
- `is_chat_model(llm: BaseLanguageModel)`

#### Documentation

This file contains 8 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/prompt_selector.py](../../../../libs/langchain/langchain_classic/chains/prompt_selector.py)
- **Keyword Index**: [prompt_selector.py_kw.md](./prompt_selector.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

