


from langgraph.graph import END, START, StateGraph

from app.graph.rag_nodes import check_grounding_node, fallback_node, generate_answer_node, grade_documents_node, retrieve_node, rewrite_query_node, route_after_grading, route_after_grounding
from app.graph.rag_state import RAGState


def build_rag_graph():

    graph = StateGraph(RAGState)

    graph.add_node("retriever",retrieve_node)
    graph.add_node("grade",grade_documents_node)
    graph.add_node("rewrite" ,rewrite_query_node)
    graph.add_node("generate",generate_answer_node)
    graph.add_node("check_grounding", check_grounding_node)
    graph.add_node("fallback", fallback_node)

    graph.add_edge(START,"retriever")
    graph.add_edge("retriever","grade")
    graph.add_conditional_edges(
        "grade",
        route_after_grading,
        {
            "generate":"generate",
            "rewrite":"rewrite",
            "fallback":"fallback"
        }
    )
    graph.add_edge("rewrite","retriever")
    graph.add_edge("generate","check_grounding")
    graph.add_conditional_edges(
        "check_grounding",
        route_after_grounding,
        {
            "finish":END,
            "rewrite":"rewrite",
            "falback":"fallback"
        }
    )
    graph.add_edge("fallback",END)

    return graph.compile()