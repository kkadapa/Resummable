from langgraph.graph import StateGraph, END
from src.state import ResumeState
from src.nodes import (
    router_node,
    tech_critic_node,
    leadership_critic_node,
    rewriter_node,
    scorer_node,
    validator_node
)

def should_continue(state: ResumeState):
    """Decides whether to finish or continue looping."""
    score = state.get("score", 0)
    iteration = state.get("iteration_count", 0)
    
    if score > 90 or iteration >= 5:
        return END
    
    # Loop back to the appropriate critic
    if state["jd_category"] == "Technical":
        return "tech_critic"
    else:
        return "leadership_critic"

def check_validation(state: ResumeState):
    """Routes based on validation result."""
    if state.get("is_valid_resume"):
        return "router"
    return END

def route_category(state: ResumeState):
    """Routes based on JD category."""
    if state["jd_category"] == "Technical":
        return "tech_critic"
    else:
        return "leadership_critic"

# Define the graph
builder = StateGraph(ResumeState)

# Add Nodes
builder.add_node("validator", validator_node)
builder.add_node("router", router_node)
builder.add_node("tech_critic", tech_critic_node)
builder.add_node("leadership_critic", leadership_critic_node)
builder.add_node("rewriter", rewriter_node)
builder.add_node("scorer", scorer_node)

# Add Edges
builder.set_entry_point("validator")

# Conditional edge from Validator
builder.add_conditional_edges(
    "validator",
    check_validation,
    {
        "router": "router",
        END: END
    }
)

# Conditional edge from Router to Critic
builder.add_conditional_edges(
    "router",
    route_category,
    {
        "tech_critic": "tech_critic",
        "leadership_critic": "leadership_critic"
    }
)

# Standard edges
builder.add_edge("tech_critic", "rewriter")
builder.add_edge("leadership_critic", "rewriter")
builder.add_edge("rewriter", "scorer")

# Conditional edge from Scorer (Loop or End)
builder.add_conditional_edges(
    "scorer",
    should_continue,
    {
        END: END,
        "tech_critic": "tech_critic",
        "leadership_critic": "leadership_critic"
    }
)

graph = builder.compile()
