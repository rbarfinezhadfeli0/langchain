# File Documentation: libs/langchain/langchain_classic/agents/types.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/types.py`
- **Filename**: `types.py`
- **Extension**: `.py`
- **Size**: 1,528 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/types.py`.

## Original Source

```py
from langchain_classic.agents.agent import BaseSingleActionAgent
from langchain_classic.agents.agent_types import AgentType
from langchain_classic.agents.chat.base import ChatAgent
from langchain_classic.agents.conversational.base import ConversationalAgent
from langchain_classic.agents.conversational_chat.base import ConversationalChatAgent
from langchain_classic.agents.mrkl.base import ZeroShotAgent
from langchain_classic.agents.openai_functions_agent.base import OpenAIFunctionsAgent
from langchain_classic.agents.openai_functions_multi_agent.base import (
    OpenAIMultiFunctionsAgent,
)
from langchain_classic.agents.react.base import ReActDocstoreAgent
from langchain_classic.agents.self_ask_with_search.base import SelfAskWithSearchAgent
from langchain_classic.agents.structured_chat.base import StructuredChatAgent

AGENT_TYPE = type[BaseSingleActionAgent] | type[OpenAIMultiFunctionsAgent]

AGENT_TO_CLASS: dict[AgentType, AGENT_TYPE] = {
    AgentType.ZERO_SHOT_REACT_DESCRIPTION: ZeroShotAgent,
    AgentType.REACT_DOCSTORE: ReActDocstoreAgent,
    AgentType.SELF_ASK_WITH_SEARCH: SelfAskWithSearchAgent,
    AgentType.CONVERSATIONAL_REACT_DESCRIPTION: ConversationalAgent,
    AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION: ChatAgent,
    AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION: ConversationalChatAgent,
    AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION: StructuredChatAgent,
    AgentType.OPENAI_FUNCTIONS: OpenAIFunctionsAgent,
    AgentType.OPENAI_MULTI_FUNCTIONS: OpenAIMultiFunctionsAgent,
}

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/types.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.agents.agent import BaseSingleActionAgent`
- `langchain_classic.agents.agent_types import AgentType`
- `langchain_classic.agents.chat.base import ChatAgent`
- `langchain_classic.agents.conversational.base import ConversationalAgent`
- `langchain_classic.agents.conversational_chat.base import ConversationalChatAgent`
- `langchain_classic.agents.mrkl.base import ZeroShotAgent`
- `langchain_classic.agents.openai_functions_agent.base import OpenAIFunctionsAgent`
- `langchain_classic.agents.openai_functions_multi_agent.base import (`
- `langchain_classic.agents.react.base import ReActDocstoreAgent`
- `langchain_classic.agents.self_ask_with_search.base import SelfAskWithSearchAgent`
- `langchain_classic.agents.structured_chat.base import StructuredChatAgent`

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/types.py](../../../../libs/langchain/langchain_classic/agents/types.py)
- **Keyword Index**: [types.py_kw.md](./types.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

