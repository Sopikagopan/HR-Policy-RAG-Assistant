from langchain_chroma import Chroma # type:ignore
from embeddings.embedding_model import get_embedding_model


def load_vector_database():

    embedding_model = get_embedding_model()

    vector_store = Chroma(
        collection_name="hr_policy_collection",
        embedding_function=embedding_model,
        persist_directory="chroma_db"
    )

    return vector_store


def search_hr_policy(query):

    vector_store = load_vector_database()

    results = vector_store.similarity_search_with_score(
        query,
        k=3
    )

    return results


if __name__ == "__main__":

    question = "What are the leave policies for employees?"

    results = search_hr_policy(question)

    print("\nUser Question:", question)

    print("\nRetrieved HR Policy Information:\n")

    for i, (doc, score) in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Similarity distance:", score)
        print("Page:", doc.metadata.get("page_label"))
        print("Content:", doc.page_content)
        print("-" * 60)
