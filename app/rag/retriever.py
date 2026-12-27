

from functools import lru_cache

from app.rag.vector_store import get_vector_store


@lru_cache(maxsize=1)
def get_retriever():

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs = {
            "k":5
        }
    )
    return retriever

# retriver = get_retriver()
# documents = retriver.invoke(
#     "VPN failure after windows update"
# )