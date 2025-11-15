# Documentation: libs/langchain/langchain_classic/output_parsers/fix.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/output_parsers/fix.py`
- **Type**: .py
- **Size**: 5557 bytes (5.43 KB)
- **Lines**: 157
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

from typing import Annotated, Any, TypeVar

from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import BaseOutputParser, StrOutputParser
from langchain_core.prompts import BasePromptTemplate
from langchain_core.runnables import Runnable, RunnableSerializable
from pydantic import SkipValidation
from typing_extensions import TypedDict, override

from langchain_classic.output_parsers.prompts import NAIVE_FIX_PROMPT

T = TypeVar("T")


class OutputFixingParserRetryChainInput(TypedDict, total=False):
    """Input for the retry chain of the OutputFixingParser."""

    instructions: str
    completion: str
    error: str


class OutputFixingParser(BaseOutputParser[T]):
    """Wrap a parser and try to fix parsing errors."""

    @classmethod
    @override
    def is_lc_serializable(cls) -> bool:
        return True

    parser: Annotated[Any, SkipValidation()]
    """The parser to use to parse the output."""
    # Should be an LLMChain but we want to avoid top-level imports from
    # langchain_classic.chains
    retry_chain: Annotated[
        RunnableSerializable[OutputFixingParserRetryChainInput, str] | Any,
        SkipValidation(),
    ]
    """The RunnableSerializable to use to retry the completion (Legacy: LLMChain)."""
    max_retries: int = 1
    """The maximum number of times to retry the parse."""
    legacy: bool = True
    """Whether to use the run or arun method of the retry_chain."""

    @classmethod
    def from_llm(
        cls,
        llm: Runnable,
        parser: BaseOutputParser[T],
        prompt: BasePromptTemplate = NAIVE_FIX_PROMPT,
        max_retries: int = 1,
    ) -> OutputFixingParser[T]:
        """Create an OutputFixingParser from a language model and a parser.

        Args:
            llm: llm to use for fixing
            parser: parser to use for parsing
            prompt: prompt to use for fixing
            max_retries: Maximum number of retries to parse.

        Returns:
            OutputFixingParser
        """
        chain = prompt | llm | StrOutputParser()
        return cls(parser=parser, retry_chain=chain, max_retries=max_retries)

    @override
    def parse(self, completion: str) -> T:
        retries = 0

        while retries <= self.max_retries:
            try:
                return self.parser.parse(completion)
            except OutputParserException as e:
                if retries == self.max_retries:
                    raise
                retries += 1
                if self.legacy and hasattr(self.retry_chain, "run"):
                    completion = self.retry_chain.run(
                        instructions=self.parser.get_format_instructions(),
                        completion=completion,
                        error=repr(e),
                    )
                else:
                    try:
                        completion = self.retry_chain.invoke(
                            {
                                "instructions": self.parser.get_format_instructions(),
                                "completion": completion,
                                "error": repr(e),
                            },
                        )
                    except (NotImplementedError, AttributeError):
                        # Case: self.parser does not have get_format_instructions
                        completion = self.retry_chain.invoke(
                            {
                                "completion": completion,
                                "error": repr(e),
                            },
                        )

        msg = "Failed to parse"
        raise OutputParserException(msg)

    @override
    async def aparse(self, completion: str) -> T:
        retries = 0

        while retries <= self.max_retries:
            try:
                return await self.parser.aparse(completion)
            except OutputParserException as e:
                if retries == self.max_retries:
                    raise
                retries += 1
                if self.legacy and hasattr(self.retry_chain, "arun"):
                    completion = await self.retry_chain.arun(
                        instructions=self.parser.get_format_instructions(),
                        completion=completion,
                        error=repr(e),
                    )
                else:
                    try:
                        completion = await self.retry_chain.ainvoke(
                            {
                                "instructions": self.parser.get_format_instructions(),
                                "completion": completion,
                                "error": repr(e),
                            },
                        )
                    except (NotImplementedError, AttributeError):
                        # Case: self.parser does not have get_format_instructions
                        completion = await self.retry_chain.ainvoke(
                            {
                                "completion": completion,
                                "error": repr(e),
                            },
                        )

        msg = "Failed to parse"
        raise OutputParserException(msg)

    @override
    def get_format_instructions(self) -> str:
        return self.parser.get_format_instructions()

    @property
    def _type(self) -> str:
        return "output_fixing"

    @property
    @override
    def OutputType(self) -> type[T]:
        return self.parser.OutputType

```

---

## High-Level Overview

**Module Description:**
Input for the retry chain of the OutputFixingParser.

**Summary:**
- **Imports**: 14 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 6 function definitions

---

## Detailed Walkthrough

### Classes

#### `OutputFixingParserRetryChainInput` (line 17)

Input for the retry chain of the OutputFixingParser.

#### `OutputFixingParser` (line 25)

Wrap a parser and try to fix parsing errors.

**Methods**: `is_lc_serializable`, `from_llm`, `parse`, `get_format_instructions`, `_type`, `OutputType`

### Functions

#### `is_lc_serializable(cls)` (line 30)

#### `from_llm(cls, llm, parser, prompt, max_retries)` (line 48)

Create an OutputFixingParser from a language model and a parser.

Args:
    llm: llm to use for fixing
    parser: parser to use for parsing
    prompt: prompt to use for fixing
    max_retries: Maximum number of retries to parse.

Returns:
    OutputFixingParser

#### `parse(self, completion)` (line 70)

#### `get_format_instructions(self)` (line 146)

#### `_type(self)` (line 150)

#### `OutputType(self)` (line 155)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `langchain_classic.output_parsers.prompts.NAIVE_FIX_PROMPT`
- `langchain_core.exceptions.OutputParserException`
- `langchain_core.output_parsers.BaseOutputParser`
- `langchain_core.output_parsers.StrOutputParser`
- `langchain_core.prompts.BasePromptTemplate`
- `langchain_core.runnables.Runnable`
- `langchain_core.runnables.RunnableSerializable`
- `pydantic.SkipValidation`
- `typing.Annotated`
- `typing.Any`
- `typing.TypeVar`
- `typing_extensions.TypedDict`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/output_parsers/fix_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
