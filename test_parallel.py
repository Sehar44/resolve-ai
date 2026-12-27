


import operator
import time
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph


class AgentState(TypedDict):
    incident: str
    findings: Annotated[list[str], operator.add]
    summary: str


def diagnostic_node(state):
    print("Diagnostic agent started")

    time.sleep(4)

    print("Diagnostic agent is completed")

    return {
        "findings": [
            "PN Configuration outdated"
        ]
    }


def knowledge_node(state):
    print("Knowledge agent started")
    time.sleep(6)

    print("knowledge agent completed")

    return {
        "findings":[
            "VPN reset requires IT approval"
        ]
    }

def aggregate_node(state):
    print("Aggregating findings")
    summary = "\n".join(
        state["findings"]
    )
    return {
        "summary": summary
    }

builder = StateGraph(AgentState)

builder.add_node("diagnostic",diagnostic_node)
builder.add_node("knowledge", knowledge_node)
builder.add_node("aggregate",aggregate_node)

#FAN-OUT
builder.add_edge(START,"diagnostic")
builder.add_edge(START, "knowledge")

#FAN-IN
builder.add_edge(
    ["diagnostic","knowledge"], #By supplying list of source nodes, we instruct LangGraph to wait for both nodes to complete before executing the aggregate node
    "aggregate"
)
builder.add_edge("aggregate",END)

graph=builder.compile()

start_time = time.perf_counter()

initial_state = {
    "incident": "VPN is not working after upgrade of windows",
    "findings": [],
    "summary": ""
}
result = graph.invoke(initial_state)

end_time = time.perf_counter()

print("\nFINAL RESULT:")

print(result)

print("\nTOTAL TIME:", end_time - start_time)
