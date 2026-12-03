import os
from dotenv import load_dotenv #type:ignore
from langchain_google_genai import ChatGoogleGenerativeAI #type:ignore

# Load environment variables
load_dotenv()

def get_gemini_model():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("Google API key not found!")

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.8-flash",
        google_api_key=api_key,
        max_retries=3,
        timeout=120
    )

    return llm


if __name__ == "__main__":

    model = get_gemini_model()

    response = model.invoke(
        "Explain HR policies in simple words."
    )

    print("Gemini connected successfully!")
    print("\nResponse:")
    print(response.content)
