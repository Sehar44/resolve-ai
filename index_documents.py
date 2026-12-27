from app.rag.vector_store import (
    create_vector_store,
    COLLECTION_NAME
)


def main():

    vector_store = create_vector_store()

    print("Vector store created successfully")

    print("\nObject type:")

    print(type(vector_store))

    collection_info = vector_store.client.get_collection(
        collection_name=COLLECTION_NAME
    )

    print("\nTotal points stored:")

    print(collection_info.points_count)

    print("\nVector configuration:")

    print(collection_info.config.params.vectors)


if __name__ == "__main__":
    main()