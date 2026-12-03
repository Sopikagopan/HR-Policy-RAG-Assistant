from langchain_core.output_parsers import StrOutputParser #type:ignore
from langchain_core.runnables import (
    RunnablePassthrough,
    RunnableLambda,
    RunnableWithMessageHistory 
)

from llm.groq_model import get_groq_model

from rag_pipeline.retrieval import get_retriever

from prompts.rag_prompt import (
    contextualize_prompt,
    rag_prompt
)

from memory.chat_memory import get_session_history


# Format retrieved documents
def format_documents(documents):

    formatted_documents = []

    for doc in documents:

        page = doc.metadata.get(
            "page_label",
            str(doc.metadata.get("page", "Unknown"))
        )

        source = doc.metadata.get(
            "source",
            "Unknown"
        )

        content = f"""
Source: {source}
Page: {page}

Content:
{doc.page_content}
"""

        formatted_documents.append(content)

    return "\n\n".join(formatted_documents)


# Create complete conversational RAG chain
def create_rag_chain():

    # Initialize Gemini
    llm = get_groq_model()

    # Initialize retriever
    retriever = get_retriever(k=5)

    # Step 1: Rewrite follow-up questions
    question_rewriter = (
        contextualize_prompt
        | llm
        | StrOutputParser()
    )

    # Step 2: Retrieve relevant HR documents
    def retrieve_context(data):

        standalone_question = data["standalone_question"]

        documents = retriever.invoke(standalone_question)

        return documents

    # Step 3: Prepare the RAG pipeline
    rag_chain = (
        RunnablePassthrough.assign(
            standalone_question=question_rewriter
        )

        .assign(
            retrieved_docs=RunnableLambda(retrieve_context)
        )

        .assign(
            context=RunnableLambda(
                lambda data: format_documents(
                    data["retrieved_docs"]
                )
            )
        )

        # Step 4: Generate the final answer
        .assign(
            answer=(
                rag_prompt
                | llm
                | StrOutputParser()
            )
        )
    )

    # Step 5: Attach conversation memory
    conversational_rag_chain = RunnableWithMessageHistory(
        rag_chain,
        get_session_history,
        input_messages_key="question",
        history_messages_key="chat_history",
        output_messages_key="answer"
    )

    return conversational_rag_chain


# Test the complete RAG pipeline
if __name__ == "__main__":

    rag_chain = create_rag_chain()

    session_id = "employee_001"

    config = {
        "configurable": {
            "session_id": session_id
        }
    }

    print("\nHR POLICY ASSISTANT")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nEmployee: ")

        if question.lower() in ["exit", "quit"]:
            break

        try:

            response = rag_chain.invoke(
                {"question": question},
                config=config
            )

            print("\nHR Assistant:")
            print(response["answer"])

            print("\nSources:")

            for doc in response["retrieved_docs"]:

                print(
                    "Document:",
                    doc.metadata.get("source")
                )

                print(
                    "Page:",
                    doc.metadata.get("page_label")
                )

        except Exception as e:

            print("Error:", str(e))
