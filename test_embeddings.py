

from app.rag.embeddings import get_embeddings


embedding_model = get_embeddings()
query="My VPN is not connecting"

query_vector = embedding_model.embed_query(query)

breakpoint()