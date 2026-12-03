import os
from dotenv import load_dotenv #type:ignore
from langchain_groq import ChatGroq #type:ignore


# Load environment variables
load_dotenv()


def get_groq_model():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "Groq API key not found! Check your .env file."
        )

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=api_key,
        temperature=0.2,
        max_retries=2
    )

    return llm


if __name__ == "__main__":

    model = get_groq_model()

    response = model.invoke(
        "Explain HR policies in simple words."
    )

    print("Groq connected successfully!")
    print("\nResponse:")
    print(response.content)
