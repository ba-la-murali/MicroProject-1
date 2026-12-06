# Define the State

class State(TypedDict):
    draft: str
    feedback: str
    status: str

# Define the Graph
workflow = StateGraph(State)

# Add Nodes
workflow.add_node("drafter", draft_agent)
workflow.add_node("reviewer", review_agent)

# Add Edges (Logic)
workflow.add_edge("drafter", "reviewer")

# Conditional Logic: If approved -> End, If rejected -> Back to Drafter
workflow.add_conditional_edges(
    "reviewer",
    lambda x: "end" if x['status'] == 'approved' else "drafter"
)

app = workflow.compile()