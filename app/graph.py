# app/graph.py

from langgraph.graph import StateGraph
from typing import TypedDict


# 🔥 STRICT state definition (IMPORTANT)
class AgentState(TypedDict, total=False):
    input: str
    plan: str
    current_step: str
    result: str


# 🧠 Planner node
def planner_node(state: AgentState):
    from app.agents.planner import planner
    return planner(state)


# ⚙️ Worker node
def worker_node(state: AgentState):
    from app.agents.worker import worker
    return worker(state)


# 🏗️ Build graph
builder = StateGraph(AgentState)

builder.add_node("planner", planner_node)
builder.add_node("worker", worker_node)

builder.set_entry_point("planner")
builder.add_edge("planner", "worker")
builder.set_finish_point("worker")

# ✅ Compile
graph = builder.compile()