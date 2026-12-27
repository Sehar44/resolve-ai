


from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_BASE = BASE_DIR / "data" / "knowledge_base"

DOCUMENT_CATEGORIES = {
    "vpn_guide.md": "network",
    "identity_guide.md": "identity",
    "security_policy.md": "security",
}


def load_and_chunk_documents() -> list[Document]:
    all_chunks = []

    markdown_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "title"),
            ("##", "section")
        ],
        strip_headers=False
    )

    recursive_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=75,
        length_function=len
    )

    for file_path in sorted(KNOWLEDGE_BASE.glob("*.md")):
        text = file_path.read_text(encoding="utf-8")
        sections = markdown_splitter.split_text(text)

        for section in sections:
            section.metadata.update({
                "source": file_path.name,
                "category": DOCUMENT_CATEGORIES.get(
                    file_path.name, "unknown"
                ),
                "version": 1
            })

        chunks = recursive_splitter.split_documents(sections)
        for index, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = f"{file_path.stem}_{index}"
        all_chunks.extend(chunks)

    return all_chunks