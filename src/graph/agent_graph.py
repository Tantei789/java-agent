from typing import TypedDict

from langgraph.graph import StateGraph, END

from memory.chat_memory import add_message
from memory.memory_summarizer import summarize

from graph.tool_selector import select_tools
from tools.tool_registry import TOOLS


class AgentState(TypedDict):
    user_input: str
    tasks: list
    result: str


# Router节点
def router(state):

    tasks = select_tools(
        state["user_input"]
    )

    return {
        "tasks": tasks
    }


# Multi Tool节点
def tool_node(state):

    user_input = state["user_input"]

    tasks = state["tasks"]

    results = []

    for tool_name in tasks:

        print(f"\n调用工具: {tool_name}\n")

        tool = TOOLS[tool_name]

        tool_result = tool(user_input)

        summary = summarize(tool_result)

        add_message(
            user=user_input,
            agent=summary,
            task=tool_name
        )

        results.append(
            f"""
====================
工具：{tool_name}
====================

{tool_result}
"""
        )

    return {
        "result": "\n".join(results)
    }


graph = StateGraph(AgentState)

graph.add_node(
    "router",
    router
)

graph.add_node(
    "tool",
    tool_node
)

graph.set_entry_point(
    "router"
)

graph.add_edge(
    "router",
    "tool"
)

graph.add_edge(
    "tool",
    END
)

agent = graph.compile()