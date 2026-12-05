from langgraph.graph import StateGraph, START, END

from state import AgentState

from nodes import (
    classify_query,
    technical_agent,
    billing_agent,
    general_agent
)


def route_query(state: AgentState):
    return state["category"]


workflow = StateGraph(AgentState)

# Register nodes
workflow.add_node("classifier", classify_query)
workflow.add_node("technical", technical_agent)
workflow.add_node("billing", billing_agent)
workflow.add_node("general", general_agent)

# Starting edge
workflow.add_edge(START, "classifier")

# Conditional edges
workflow.add_conditional_edges(
    "classifier",
    route_query,
    {
        "technical": "technical",
        "billing": "billing",
        "general": "general"
    }
)

# Ending edges
workflow.add_edge("technical", END)
workflow.add_edge("billing", END)
workflow.add_edge("general", END)

# Compile graph
graph = workflow.compile()