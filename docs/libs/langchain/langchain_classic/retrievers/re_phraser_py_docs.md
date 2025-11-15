# Documentation: libs/langchain/langchain_classic/retrievers/re_phraser.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/retrievers/re_phraser.py`
- **Type**: .py
- **Size**: 2807 bytes (2.74 KB)
- **Lines**: 93
- **Last Modified**: 1763196664.0

---

## Original Source

```py
import logging

from langchain_core.callbacks import (
    AsyncCallbackManagerForRetrieverRun,
    CallbackManagerForRetrieverRun,
)
from langchain_core.documents import Document
from langchain_core.language_models import BaseLLM
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import BasePromptTemplate
from langchain_core.prompts.prompt import PromptTemplate
from langchain_core.retrievers import BaseRetriever
from langchain_core.runnables import Runnable

logger = logging.getLogger(__name__)

# Default template
DEFAULT_TEMPLATE = """You are an assistant tasked with taking a natural language \
query from a user and converting it into a query for a vectorstore. \
In this process, you strip out information that is not relevant for \
the retrieval task. Here is the user query: {question}"""

# Default prompt
DEFAULT_QUERY_PROMPT = PromptTemplate.from_template(DEFAULT_TEMPLATE)


class RePhraseQueryRetriever(BaseRetriever):
    """Given a query, use an LLM to re-phrase it.

    Then, retrieve docs for the re-phrased query.
    """

    retriever: BaseRetriever
    llm_chain: Runnable

    @classmethod
    def from_llm(
        cls,
        retriever: BaseRetriever,
        llm: BaseLLM,
        prompt: BasePromptTemplate = DEFAULT_QUERY_PROMPT,
    ) -> "RePhraseQueryRetriever":
        """Initialize from llm using default template.

        The prompt used here expects a single input: `question`

        Args:
            retriever: retriever to query documents from
            llm: llm for query generation using DEFAULT_QUERY_PROMPT
            prompt: prompt template for query generation

        Returns:
            RePhraseQueryRetriever
        """
        llm_chain = prompt | llm | StrOutputParser()
        return cls(
            retriever=retriever,
            llm_chain=llm_chain,
        )

    def _get_relevant_documents(
        self,
        query: str,
        *,
        run_manager: CallbackManagerForRetrieverRun,
    ) -> list[Document]:
        """Get relevant documents given a user question.

        Args:
            query: user question
            run_manager: callback handler to use

        Returns:
            Relevant documents for re-phrased question
        """
        re_phrased_question = self.llm_chain.invoke(
            query,
            {"callbacks": run_manager.get_child()},
        )
        logger.info("Re-phrased question: %s", re_phrased_question)
        return self.retriever.invoke(
            re_phrased_question,
            config={"callbacks": run_manager.get_child()},
        )

    async def _aget_relevant_documents(
        self,
        query: str,
        *,
        run_manager: AsyncCallbackManagerForRetrieverRun,
    ) -> list[Document]:
        raise NotImplementedError

```

---

## High-Level Overview

**Module Description:**
Given a query, use an LLM to re-phrase it.

    Then, retrieve docs for the re-phrased query.
    

**Summary:**
- **Imports**: 10 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Classes

#### `RePhraseQueryRetriever` (line 27)

Given a query, use an LLM to re-phrase it.

Then, retrieve docs for the re-phrased query.

**Methods**: `from_llm`, `_get_relevant_documents`

### Functions

#### `from_llm(cls, retriever, llm, prompt)` (line 37)

Initialize from llm using default template.

The prompt used here expects a single input: `question`

Args:
    retriever: retriever to query documents from
    llm: llm for query generation using DEFAULT_QUERY_PROMPT
    prompt: prompt template for query generation

Returns:
    RePhraseQueryRetriever

#### `_get_relevant_documents(self, query)` (line 61)

Get relevant documents given a user question.

Args:
    query: user question
    run_manager: callback handler to use

Returns:
    Relevant documents for re-phrased question

### Dependencies

**Imported modules:**
- `langchain_core.callbacks.AsyncCallbackManagerForRetrieverRun`
- `langchain_core.callbacks.CallbackManagerForRetrieverRun`
- `langchain_core.documents.Document`
- `langchain_core.language_models.BaseLLM`
- `langchain_core.output_parsers.StrOutputParser`
- `langchain_core.prompts.BasePromptTemplate`
- `langchain_core.prompts.prompt.PromptTemplate`
- `langchain_core.retrievers.BaseRetriever`
- `langchain_core.runnables.Runnable`
- `logging`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/retrievers/re_phraser_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
