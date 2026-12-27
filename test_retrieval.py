

from app.rag.vector_store import get_vector_store
from qdrant_client import models

vector_store = get_vector_store()
query = input("Please enter your query")


#This is similarity search without scores
# results = vector_store.similarity_search(
#     query=query,
#     k=3
# )
# print(results)

#Similarity search with scores
score_results = vector_store.similarity_search_with_score(
    query=query,
    k=3
)
for doc,score in score_results:
    print("\nScore", score)
    print("Content:", doc.page_content)
    print("Source:", doc.metadata["source"])


#Applying metadata filtering
network_filter = models.Filter(
    must=[
        models.FieldCondition(
            key="metadata.category",
            match=models.MatchValue(
                value="network"
            )
        )
    ]
)
policy_filter = models.Filter(
    must=[
        models.FieldCondition(
            key="metadata.category",
            match=models.MatchAny(
                any=["network","security"]
            )
        )
    ]
)

results = vector_store.similarity_search(
    query=query,
    k=3,
    filter=network_filter
)
print(results)