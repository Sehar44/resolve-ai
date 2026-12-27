

from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import (
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware
)
from app.llm import get_llm
from app.rag.retriever import get_retriever


@tool
def search_knowledge_base(query: str)-> list[dict]:
    """
    Search enterprise IT troubleshooting guides,
    internal security policies, approval requirements
    and incident escalation procedures.

    Use this tool when enterprise-specific
    information is required.
    """
    retriever = get_retriever()

    documents = retriever.invoke(query)
    results = []
    for doc in documents:
        results.append({
            "content": doc.page_content,
            "source":doc.metadata.get("source"),
            "section": doc.metadata.get("section"),
            "chunk_id": doc.metadata.get("chunk_id")
        })
    return results
