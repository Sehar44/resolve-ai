

from typing import TypedDict

from langchain_core.documents import Document


class RAGState(TypedDict):

    user_query: str #Original user query
    query: str #Current retrieval query
    documents: list[Document]
    sufficient: bool
    grading_reason: str
    answer: str
    retry_count: int
    grounded: bool
    status: str
