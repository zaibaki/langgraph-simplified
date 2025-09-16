from src.state import State
from src.llm import llm

def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}