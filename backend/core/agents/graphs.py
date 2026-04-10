from langgraph.graph import StateGraph

class State(dict):
    pass

def mock_search(query):
    return f"Result for: {query}"

# Planner
def planner(state):
    question = state["question"]
    plan = f"Search for: {question}"
    return {"plan": plan}

# Researcher
def researcher(state):
    plan = state["plan"]
    query = plan.replace("Search for: ", "")
    result = mock_search(query)
    return {"result": result}

# Final
def final(state):
    return {"answer": state["result"]}

builder = StateGraph(State)

builder.add_node("planner", planner)
builder.add_node("researcher", researcher)
builder.add_node("final", final)

builder.set_entry_point("planner")

builder.add_edge("planner", "researcher")
builder.add_edge("researcher", "final")

graph = builder.compile()