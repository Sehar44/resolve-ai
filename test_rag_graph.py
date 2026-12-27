

from app.graph.rag_graph import build_rag_graph


graph = build_rag_graph()

user_query = input("Please neter your query:\n")

initial_state = {
    "user_query": user_query,
    "query": user_query,
    "documents": [],
    "sufficient": False,
    "grading_reason": "",
    "answer": "",
    "retry_count":0,
    "grounded":False,
    "status":"started"
}

result = graph.invoke(initial_state)

print("\nFINAL RESULT")

print("Answer:", result["answer"])

print("Status:", result["status"])

print("Retries:", result["retry_count"])

print("Grounded:", result["grounded"])

print("Final query:", result["query"])