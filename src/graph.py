
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from src.state import State
from src.nodes import chatbot


#initialize the state graph with the State TypedDict
graph_builder = StateGraph(State)

# The first argument is the unique node name
# The second argument is the function or object that will be called whenever
# the node is used.
graph_builder.add_node("chatbot", chatbot)

#add an entry point
graph_builder.add_edge(START, "chatbot")

#add an exit point
graph_builder.add_edge("chatbot", END)

#compile the graph
graph = graph_builder.compile()

