from langchain_chroma import Chroma #type:ignore

from embeddings.embedding_model import get_embedding_model


DB_PATH = "chroma_db"
COLLECTION_NAME = "hr_policy_collection"


def get_vector_store():

    embedding_model = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=DB_PATH
    )

    return vector_store


def get_retriever(k=5):

    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )

    return retriever


def retrieve_documents(question, k=5):

    retriever = get_retriever(k)

    documents = retriever.invoke(question)

    return documents


def retrieve_with_scores(question, k=5):

    vector_store = get_vector_store()

    results = vector_store.similarity_search_with_score(
        question,
        k=k
    )

    return results


if __name__ == "__main__":

    question = "What is the annual leave policy?"

    results = retrieve_with_scores(question)

    print("Employee Question:", question)

    for i, (doc, score) in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Distance:", score)
        print("Page:", doc.metadata.get("page_label"))
        print("Source:", doc.metadata.get("source"))
        print("Content:", doc.page_content)

        print("-" * 60)
