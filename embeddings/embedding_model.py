from langchain_huggingface import HuggingFaceEmbeddings #type:ignore


def get_embedding_model():

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embedding_model


if __name__ == "__main__":

    model = get_embedding_model()

    text = "Employees are entitled to annual leave."

    vector = model.embed_query(text)

    print("Embedding generated successfully!")
    print("Vector dimensions:", len(vector))
    print("First 10 values:", vector[:10])
