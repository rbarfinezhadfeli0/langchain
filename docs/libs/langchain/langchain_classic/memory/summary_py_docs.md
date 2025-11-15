# Documentation: libs/langchain/langchain_classic/memory/summary.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/memory/summary.py`
- **Type**: .py
- **Size**: 5586 bytes (5.46 KB)
- **Lines**: 169
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

from typing import Any

from langchain_core._api import deprecated
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.language_models import BaseLanguageModel
from langchain_core.messages import BaseMessage, SystemMessage, get_buffer_string
from langchain_core.prompts import BasePromptTemplate
from langchain_core.utils import pre_init
from pydantic import BaseModel
from typing_extensions import override

from langchain_classic.chains.llm import LLMChain
from langchain_classic.memory.chat_memory import BaseChatMemory
from langchain_classic.memory.prompt import SUMMARY_PROMPT


@deprecated(
    since="0.2.12",
    removal="1.0",
    message=(
        "Refer here for how to incorporate summaries of conversation history: "
        "https://langchain-ai.github.io/langgraph/how-tos/memory/add-summary-conversation-history/"
    ),
)
class SummarizerMixin(BaseModel):
    """Mixin for summarizer."""

    human_prefix: str = "Human"
    ai_prefix: str = "AI"
    llm: BaseLanguageModel
    prompt: BasePromptTemplate = SUMMARY_PROMPT
    summary_message_cls: type[BaseMessage] = SystemMessage

    def predict_new_summary(
        self,
        messages: list[BaseMessage],
        existing_summary: str,
    ) -> str:
        """Predict a new summary based on the messages and existing summary.

        Args:
            messages: List of messages to summarize.
            existing_summary: Existing summary to build upon.

        Returns:
            A new summary string.
        """
        new_lines = get_buffer_string(
            messages,
            human_prefix=self.human_prefix,
            ai_prefix=self.ai_prefix,
        )

        chain = LLMChain(llm=self.llm, prompt=self.prompt)
        return chain.predict(summary=existing_summary, new_lines=new_lines)

    async def apredict_new_summary(
        self,
        messages: list[BaseMessage],
        existing_summary: str,
    ) -> str:
        """Predict a new summary based on the messages and existing summary.

        Args:
            messages: List of messages to summarize.
            existing_summary: Existing summary to build upon.

        Returns:
            A new summary string.
        """
        new_lines = get_buffer_string(
            messages,
            human_prefix=self.human_prefix,
            ai_prefix=self.ai_prefix,
        )

        chain = LLMChain(llm=self.llm, prompt=self.prompt)
        return await chain.apredict(summary=existing_summary, new_lines=new_lines)


@deprecated(
    since="0.3.1",
    removal="1.0.0",
    message=(
        "Please see the migration guide at: "
        "https://python.langchain.com/docs/versions/migrating_memory/"
    ),
)
class ConversationSummaryMemory(BaseChatMemory, SummarizerMixin):
    """Continually summarizes the conversation history.

    The summary is updated after each conversation turn.
    The implementations returns a summary of the conversation history which
    can be used to provide context to the model.
    """

    buffer: str = ""
    memory_key: str = "history"

    @classmethod
    def from_messages(
        cls,
        llm: BaseLanguageModel,
        chat_memory: BaseChatMessageHistory,
        *,
        summarize_step: int = 2,
        **kwargs: Any,
    ) -> ConversationSummaryMemory:
        """Create a ConversationSummaryMemory from a list of messages.

        Args:
            llm: The language model to use for summarization.
            chat_memory: The chat history to summarize.
            summarize_step: Number of messages to summarize at a time.
            **kwargs: Additional keyword arguments to pass to the class.

        Returns:
            An instance of ConversationSummaryMemory with the summarized history.
        """
        obj = cls(llm=llm, chat_memory=chat_memory, **kwargs)
        for i in range(0, len(obj.chat_memory.messages), summarize_step):
            obj.buffer = obj.predict_new_summary(
                obj.chat_memory.messages[i : i + summarize_step],
                obj.buffer,
            )
        return obj

    @property
    def memory_variables(self) -> list[str]:
        """Will always return list of memory variables."""
        return [self.memory_key]

    @override
    def load_memory_variables(self, inputs: dict[str, Any]) -> dict[str, Any]:
        """Return history buffer."""
        if self.return_messages:
            buffer: Any = [self.summary_message_cls(content=self.buffer)]
        else:
            buffer = self.buffer
        return {self.memory_key: buffer}

    @pre_init
    def validate_prompt_input_variables(cls, values: dict) -> dict:
        """Validate that prompt input variables are consistent."""
        prompt_variables = values["prompt"].input_variables
        expected_keys = {"summary", "new_lines"}
        if expected_keys != set(prompt_variables):
            msg = (
                "Got unexpected prompt input variables. The prompt expects "
                f"{prompt_variables}, but it should have {expected_keys}."
            )
            raise ValueError(msg)
        return values

    def save_context(self, inputs: dict[str, Any], outputs: dict[str, str]) -> None:
        """Save context from this conversation to buffer."""
        super().save_context(inputs, outputs)
        self.buffer = self.predict_new_summary(
            self.chat_memory.messages[-2:],
            self.buffer,
        )

    def clear(self) -> None:
        """Clear memory contents."""
        super().clear()
        self.buffer = ""

```

---

## High-Level Overview

**Module Description:**
Mixin for summarizer.

**Summary:**
- **Imports**: 15 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 7 function definitions

---

## Detailed Walkthrough

### Classes

#### `SummarizerMixin` (line 27)

Mixin for summarizer.

**Methods**: `predict_new_summary`

#### `ConversationSummaryMemory` (line 91)

Continually summarizes the conversation history.

The summary is updated after each conversation turn.
The implementations returns a summary of the conversation history which
can be used to provide context to the model.

**Methods**: `from_messages`, `memory_variables`, `load_memory_variables`, `validate_prompt_input_variables`, `save_context`, `clear`

### Functions

#### `predict_new_summary(self, messages, existing_summary)` (line 36)

Predict a new summary based on the messages and existing summary.

Args:
    messages: List of messages to summarize.
    existing_summary: Existing summary to build upon.

Returns:
    A new summary string.

#### `from_messages(cls, llm, chat_memory)` (line 103)

Create a ConversationSummaryMemory from a list of messages.

Args:
    llm: The language model to use for summarization.
    chat_memory: The chat history to summarize.
    summarize_step: Number of messages to summarize at a time.
    **kwargs: Additional keyword arguments to pass to the class.

Returns:
    An instance of ConversationSummaryMemory with the summarized history.

#### `memory_variables(self)` (line 131)

Will always return list of memory variables.

#### `load_memory_variables(self, inputs)` (line 136)

Return history buffer.

#### `validate_prompt_input_variables(cls, values)` (line 145)

Validate that prompt input variables are consistent.

#### `save_context(self, inputs, outputs)` (line 157)

Save context from this conversation to buffer.

#### `clear(self)` (line 165)

Clear memory contents.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_classic.chains.llm.LLMChain`
- `langchain_classic.memory.chat_memory.BaseChatMemory`
- `langchain_classic.memory.prompt.SUMMARY_PROMPT`
- `langchain_core._api.deprecated`
- `langchain_core.chat_history.BaseChatMessageHistory`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.messages.BaseMessage`
- `langchain_core.messages.SystemMessage`
- `langchain_core.messages.get_buffer_string`
- `langchain_core.prompts.BasePromptTemplate`
- `langchain_core.utils.pre_init`
- `pydantic.BaseModel`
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

Look for tests in: `libs/langchain/langchain_classic/memory/summary_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
