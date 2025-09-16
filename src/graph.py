
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from src.state import State
from src.nodes import chatbot
from src.nodes import tool_node, route_tools
from src.memory import memory



#initialize the state graph with the State TypedDict
graph_builder = StateGraph(State)

# The first argument is the unique node name
# The second argument is the function or object that will be called whenever
# the node is used.


# The `tools_condition` function returns "tools" if the chatbot asks to use a tool, and "END" if
# it is fine directly responding. This conditional routing defines the main agent loop.
graph_builder.add_conditional_edges(
    "chatbot",
    route_tools,
    {"tools": "tools", END: END},
)
# Any time a tool is called, we return to the chatbot to decide the next step
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", tool_node)
graph = graph_builder.compile(checkpointer=memory)