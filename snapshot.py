from src.graph import graph

def capture_snapshot():
    """Capture a snapshot of the current graph state."""
    config = {"configurable": {"thread_id": "2"}}
    snapshot = graph.get_state(config)
    print("Snapshot:", snapshot)
    
capture_snapshot()