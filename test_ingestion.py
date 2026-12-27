from app.rag.ingestion import (
    load_and_chunk_documents
)


chunks = load_and_chunk_documents()

breakpoint()


print("\nTOTAL CHUNKS:", len(chunks))

print("\nRETURN TYPE:", type(chunks))


for index, chunk in enumerate(chunks):

    print("\n" + "=" * 50)

    print("CHUNK NUMBER:", index)

    print("OBJECT TYPE:", type(chunk))

    print("CONTENT LENGTH:", len(chunk.page_content))

    print("\nCONTENT:")

    print(chunk.page_content)

    print("\nMETADATA:")

    print(chunk.metadata)