# File Documentation: libs/langchain_v1/tests/unit_tests/agents/test_react_agent.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/test_react_agent.py`
- **Filename**: `test_react_agent.py`
- **Extension**: `.py`
- **Size**: 33,508 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/test_react_agent.py`.

## Original Source

```py
# import dataclasses
# import inspect
# from types import UnionType
# from typing import (
#     Annotated,
#     Union,
# )

# import pytest
# from langchain_core.language_models import BaseChatModel
# from langchain_core.messages import (
#     AIMessage,
#     HumanMessage,
#     MessageLikeRepresentation,
#     RemoveMessage,
#     SystemMessage,
#     ToolCall,
#     ToolMessage,
# )
# from langchain_core.runnables import RunnableConfig, RunnableLambda
# from langchain_core.tools import BaseTool, InjectedToolCallId, ToolException
# from langchain_core.tools import tool as dec_tool
# from langgraph.checkpoint.base import BaseCheckpointSaver
# from langgraph.graph import START, MessagesState, StateGraph
# from langgraph.graph.message import REMOVE_ALL_MESSAGES
# from langgraph.runtime import Runtime
# from langgraph.store.base import BaseStore
# from langgraph.store.memory import InMemoryStore
# from langgraph.types import Command, Interrupt, interrupt
# from pydantic import BaseModel, Field
# from typing_extensions import TypedDict

# from langchain.agents import (
#     AgentState,
#     create_agent,
# )
# from langchain.tools import (
#     ToolNode,
#     InjectedState,
#     InjectedStore,
# )
# from langchain.tools.tool_node import (
#     _get_state_args,
#     _infer_handled_types,
# )

# from .any_str import AnyStr
# from .messages import _AnyIdHumanMessage, _AnyIdToolMessage
# from .model import FakeToolCallingModel

# pytestmark = pytest.mark.anyio


# def test_no_prompt(sync_checkpointer: BaseCheckpointSaver) -> None:
#     model = FakeToolCallingModel()

#     agent = create_agent(
#         model,
#         [],
#         checkpointer=sync_checkpointer,
#     )
#     inputs = [HumanMessage("hi?")]
#     thread = {"configurable": {"thread_id": "123"}}
#     response = agent.invoke({"messages": inputs}, thread, debug=True)
#     expected_response = {"messages": [*inputs, AIMessage(content="hi?", id="0")]}
#     assert response == expected_response

#     saved = sync_checkpointer.get_tuple(thread)
#     assert saved is not None
#     assert saved.checkpoint["channel_values"] == {
#         "messages": [
#             _AnyIdHumanMessage(content="hi?"),
#             AIMessage(content="hi?", id="0"),
#         ],
#     }
#     assert saved.metadata == {
#         "parents": {},
#         "source": "loop",
#         "step": 1,
#     }
#     assert saved.pending_writes == []


# async def test_no_prompt_async(async_checkpointer: BaseCheckpointSaver) -> None:
#     model = FakeToolCallingModel()

#     agent = create_agent(model, [], checkpointer=async_checkpointer)
#     inputs = [HumanMessage("hi?")]
#     thread = {"configurable": {"thread_id": "123"}}
#     response = await agent.ainvoke({"messages": inputs}, thread, debug=True)
#     expected_response = {"messages": [*inputs, AIMessage(content="hi?", id="0")]}
#     assert response == expected_response

#     saved = await async_checkpointer.aget_tuple(thread)
#     assert saved is not None
#     assert saved.checkpoint["channel_values"] == {
#         "messages": [
#             _AnyIdHumanMessage(content="hi?"),
#             AIMessage(content="hi?", id="0"),
#         ],
#     }
#     assert saved.metadata == {
#         "parents": {},
#         "source": "loop",
#         "step": 1,
#     }
#     assert saved.pending_writes == []


# def test_system_message_prompt() -> None:
#     prompt = SystemMessage(content="Foo")
#     agent = create_agent(FakeToolCallingModel(), [], system_prompt=prompt)
#     inputs = [HumanMessage("hi?")]
#     response = agent.invoke({"messages": inputs})
#     expected_response = {"messages": [*inputs, AIMessage(content="Foo-hi?", id="0", tool_calls=[])]}
#     assert response == expected_response


# def test_string_prompt() -> None:
#     prompt = "Foo"
#     agent = create_agent(FakeToolCallingModel(), [], system_prompt=prompt)
#     inputs = [HumanMessage("hi?")]
#     response = agent.invoke({"messages": inputs})
#     expected_response = {"messages": [*inputs, AIMessage(content="Foo-hi?", id="0", tool_calls=[])]}
#     assert response == expected_response


# def test_callable_prompt() -> None:
#     def prompt(state):
#         modified_message = f"Bar {state['messages'][-1].content}"
#         return [HumanMessage(content=modified_message)]

#     agent = create_agent(FakeToolCallingModel(), [], system_prompt=prompt)
#     inputs = [HumanMessage("hi?")]
#     response = agent.invoke({"messages": inputs})
#     expected_response = {"messages": [*inputs, AIMessage(content="Bar hi?", id="0")]}
#     assert response == expected_response


# async def test_callable_prompt_async() -> None:
#     async def prompt(state):
#         modified_message = f"Bar {state['messages'][-1].content}"
#         return [HumanMessage(content=modified_message)]

#     agent = create_agent(FakeToolCallingModel(), [], system_prompt=prompt)
#     inputs = [HumanMessage("hi?")]
#     response = await agent.ainvoke({"messages": inputs})
#     expected_response = {"messages": [*inputs, AIMessage(content="Bar hi?", id="0")]}
#     assert response == expected_response


# def test_runnable_prompt() -> None:
#     prompt = RunnableLambda(
#         lambda state: [HumanMessage(content=f"Baz {state['messages'][-1].content}")]
#     )

#     agent = create_agent(FakeToolCallingModel(), [], system_prompt=prompt)
#     inputs = [HumanMessage("hi?")]
#     response = agent.invoke({"messages": inputs})
#     expected_response = {"messages": [*inputs, AIMessage(content="Baz hi?", id="0")]}
#     assert response == expected_response


# def test_prompt_with_store() -> None:
#     def add(a: int, b: int):
#         """Adds a and b"""
#         return a + b

#     in_memory_store = InMemoryStore()
#     in_memory_store.put(("memories", "1"), "user_name", {"data": "User name is Alice"})
#     in_memory_store.put(("memories", "2"), "user_name", {"data": "User name is Bob"})

#     def prompt(state, config, *, store):
#         user_id = config["configurable"]["user_id"]
#         system_str = store.get(("memories", user_id), "user_name").value["data"]
#         return [SystemMessage(system_str)] + state["messages"]

#     def prompt_no_store(state, config):
#         return SystemMessage("foo") + state["messages"]

#     model = FakeToolCallingModel()

#     # test state modifier that uses store works
#     agent = create_agent(
#         model,
#         [add],
#         prompt=prompt,
#         store=in_memory_store,
#     )
#     response = agent.invoke({"messages": [("user", "hi")]}, {"configurable": {"user_id": "1"}})
#     assert response["messages"][-1].content == "User name is Alice-hi"

#     # test state modifier that doesn't use store works
#     agent = create_agent(
#         model,
#         [add],
#         prompt=prompt_no_store,
#         store=in_memory_store,
#     )
#     response = agent.invoke({"messages": [("user", "hi")]}, {"configurable": {"user_id": "2"}})
#     assert response["messages"][-1].content == "foo-hi"


# async def test_prompt_with_store_async() -> None:
#     async def add(a: int, b: int):
#         """Adds a and b"""
#         return a + b

#     in_memory_store = InMemoryStore()
#     await in_memory_store.aput(("memories", "1"), "user_name", {"data": "User name is Alice"})
#     await in_memory_store.aput(("memories", "2"), "user_name", {"data": "User name is Bob"})

#     async def prompt(state, config, *, store):
#         user_id = config["configurable"]["user_id"]
#         system_str = (await store.aget(("memories", user_id), "user_name")).value["data"]
#         return [SystemMessage(system_str)] + state["messages"]

#     async def prompt_no_store(state, config):
#         return SystemMessage("foo") + state["messages"]

#     model = FakeToolCallingModel()

#     # test state modifier that uses store works
#     agent = create_agent(model, [add], system_prompt=prompt, store=in_memory_store)
#     response = await agent.ainvoke(
#         {"messages": [("user", "hi")]}, {"configurable": {"user_id": "1"}}
#     )
#     assert response["messages"][-1].content == "User name is Alice-hi"

#     # test state modifier that doesn't use store works
#     agent = create_agent(model, [add], system_prompt=prompt_no_store, store=in_memory_store)
#     response = await agent.ainvoke(
#         {"messages": [("user", "hi")]}, {"configurable": {"user_id": "2"}}
#     )
#     assert response["messages"][-1].content == "foo-hi"


# @pytest.mark.parametrize("tool_style", ["openai", "anthropic"])
# @pytest.mark.parametrize("include_builtin", [True, False])
# def test_model_with_tools(tool_style: str, include_builtin: bool) -> None:
#     model = FakeToolCallingModel(tool_style=tool_style)

#     @dec_tool
#     def tool1(some_val: int) -> str:
#         """Tool 1 docstring."""
#         return f"Tool 1: {some_val}"

#     @dec_tool
#     def tool2(some_val: int) -> str:
#         """Tool 2 docstring."""
#         return f"Tool 2: {some_val}"

#     tools: list[BaseTool | dict] = [tool1, tool2]
#     if include_builtin:
#         tools.append(
#             {
#                 "type": "mcp",
#                 "server_label": "atest_sever",
#                 "server_url": "https://some.mcp.somewhere.com/sse",
#                 "headers": {"foo": "bar"},
#                 "allowed_tools": [
#                     "mcp_tool_1",
#                     "set_active_account",
#                     "get_url_markdown",
#                     "get_url_screenshot",
#                 ],
#                 "require_approval": "never",
#             }
#         )
#     # check valid agent constructor
#     with pytest.raises(ValueError):
#         create_agent(
#             model.bind_tools(tools),
#             tools,
#         )


# # Test removed: _validate_chat_history function no longer exists
# # def test__validate_messages() -> None:
# #     pass


# def test__infer_handled_types() -> None:
#     def handle(e) -> str:  # type: ignore
#         return ""

#     def handle2(e: Exception) -> str:
#         return ""

#     def handle3(e: ValueError | ToolException) -> str:
#         return ""

#     def handle4(e: Union[ValueError, ToolException]) -> str:
#         return ""

#     class Handler:
#         def handle(self, e: ValueError) -> str:
#             return ""

#     handle5 = Handler().handle

#     def handle6(e: Union[Union[TypeError, ValueError], ToolException]) -> str:
#         return ""

#     expected: tuple = (Exception,)
#     actual = _infer_handled_types(handle)
#     assert expected == actual

#     expected = (Exception,)
#     actual = _infer_handled_types(handle2)
#     assert expected == actual

#     expected = (ValueError, ToolException)
#     actual = _infer_handled_types(handle3)
#     assert expected == actual

#     expected = (ValueError, ToolException)
#     actual = _infer_handled_types(handle4)
#     assert expected == actual

#     expected = (ValueError,)
#     actual = _infer_handled_types(handle5)
#     assert expected == actual

#     expected = (TypeError, ValueError, ToolException)
#     actual = _infer_handled_types(handle6)
#     assert expected == actual

#     with pytest.raises(ValueError):

#         def handler(e: str) -> str:
#             return ""

#         _infer_handled_types(handler)

#     with pytest.raises(ValueError):

#         def handler(e: list[Exception]) -> str:
#             return ""

#         _infer_handled_types(handler)

#     with pytest.raises(ValueError):

#         def handler(e: Union[str, int]) -> str:
#             return ""

#         _infer_handled_types(handler)


# def test_react_agent_with_structured_response() -> None:
#     class WeatherResponse(BaseModel):
#         temperature: float = Field(description="The temperature in fahrenheit")

#     tool_calls = [
#         [{"args": {}, "id": "1", "name": "get_weather"}],
#         [{"name": "WeatherResponse", "id": "2", "args": {"temperature": 75}}],
#     ]

#     def get_weather() -> str:
#         """Get the weather"""
#         return "The weather is sunny and 75°F."

#     expected_structured_response = WeatherResponse(temperature=75)
#     model = FakeToolCallingModel[WeatherResponse](
#         tool_calls=tool_calls, structured_response=expected_structured_response
#     )
#     agent = create_agent(
#         model,
#         [get_weather],
#         response_format=WeatherResponse,
#     )
#     response = agent.invoke({"messages": [HumanMessage("What's the weather?")]})
#     assert response["structured_response"] == expected_structured_response
#     assert len(response["messages"]) == 5

#     # Check message types in message history
#     msg_types = [m.type for m in response["messages"]]
#     assert msg_types == [
#         "human",  # "What's the weather?"
#         "ai",  # "What's the weather?"
#         "tool",  # "The weather is sunny and 75°F."
#         "ai",  # structured response
#         "tool",  # artificial tool message
#     ]

#     assert [m.content for m in response["messages"]] == [
#         "What's the weather?",
#         "What's the weather?",
#         "The weather is sunny and 75°F.",
#         "What's the weather?-What's the weather?-The weather is sunny and 75°F.",
#         "Returning structured response: {'temperature': 75.0}",
#     ]


# class CustomState(AgentState):
#     user_name: str


# def test_react_agent_update_state(
#     sync_checkpointer: BaseCheckpointSaver,
# ) -> None:
#     @dec_tool
#     def get_user_name(tool_call_id: Annotated[str, InjectedToolCallId]):
#         """Retrieve user name"""
#         user_name = interrupt("Please provider user name:")
#         return Command(
#             update={
#                 "user_name": user_name,
#                 "messages": [
#                     ToolMessage("Successfully retrieved user name", tool_call_id=tool_call_id)
#                 ],
#             }
#         )

#     def prompt(state: CustomState):
#         user_name = state.get("user_name")
#         if user_name is None:
#             return state["messages"]

#         system_msg = f"User name is {user_name}"
#         return [{"role": "system", "content": system_msg}] + state["messages"]

#     tool_calls = [[{"args": {}, "id": "1", "name": "get_user_name"}]]
#     model = FakeToolCallingModel(tool_calls=tool_calls)
#     agent = create_agent(
#         model,
#         [get_user_name],
#         state_schema=CustomState,
#         prompt=prompt,
#         checkpointer=sync_checkpointer,
#     )
#     config = {"configurable": {"thread_id": "1"}}
#     # Run until interrupted
#     agent.invoke({"messages": [("user", "what's my name")]}, config)
#     # supply the value for the interrupt
#     response = agent.invoke(Command(resume="Archibald"), config)
#     # confirm that the state was updated
#     assert response["user_name"] == "Archibald"
#     assert len(response["messages"]) == 4
#     tool_message: ToolMessage = response["messages"][-2]
#     assert tool_message.content == "Successfully retrieved user name"
#     assert tool_message.tool_call_id == "1"
#     assert tool_message.name == "get_user_name"


# def test_react_agent_parallel_tool_calls(
#     sync_checkpointer: BaseCheckpointSaver,
# ) -> None:
#     human_assistance_execution_count = 0

#     @dec_tool
#     def human_assistance(query: str) -> str:
#         """Request assistance from a human."""
#         nonlocal human_assistance_execution_count
#         human_response = interrupt({"query": query})
#         human_assistance_execution_count += 1
#         return human_response["data"]

#     get_weather_execution_count = 0

#     @dec_tool
#     def get_weather(location: str) -> str:
#         """Use this tool to get the weather."""
#         nonlocal get_weather_execution_count
#         get_weather_execution_count += 1
#         return "It's sunny!"

#     tool_calls = [
#         [
#             {"args": {"location": "sf"}, "id": "1", "name": "get_weather"},
#             {"args": {"query": "request help"}, "id": "2", "name": "human_assistance"},
#         ],
#         [],
#     ]
#     model = FakeToolCallingModel(tool_calls=tool_calls)
#     agent = create_agent(
#         model,
#         [human_assistance, get_weather],
#         checkpointer=sync_checkpointer,
#     )
#     config = {"configurable": {"thread_id": "1"}}
#     query = "Get user assistance and also check the weather"
#     message_types = []
#     for event in agent.stream({"messages": [("user", query)]}, config, stream_mode="values"):
#         if messages := event.get("messages"):
#             message_types.append([m.type for m in messages])

#     assert message_types == [
#         ["human"],
#         ["human", "ai"],
#         ["human", "ai", "tool"],
#     ]

#     # Resume
#     message_types = []
#     for event in agent.stream(Command(resume={"data": "Hello"}), config, stream_mode="values"):
#         if messages := event.get("messages"):
#             message_types.append([m.type for m in messages])

```

*(Showing first 500 of 988 lines)*

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/test_react_agent.py`

This file contains 988 lines of code/content.

### Python File Analysis

#### Documentation

This file contains 11 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/test_react_agent.py](../../../../../libs/langchain_v1/tests/unit_tests/agents/test_react_agent.py)
- **Keyword Index**: [test_react_agent.py_kw.md](./test_react_agent.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

