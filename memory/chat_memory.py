from langchain_core.chat_history import InMemoryChatMessageHistory #type:ignore


# Store conversation histories by session ID
store = {}


def get_session_history(session_id: str):

    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]


if __name__ == "__main__":

    session_id = "employee_001"

    # Get conversation history
    history = get_session_history(session_id)

    # Add employee message
    history.add_user_message(
        "What is the annual leave policy?"
    )

    # Add assistant response
    history.add_ai_message(
        "According to the HR handbook, annual leave is..."
    )

    # Add follow-up question
    history.add_user_message(
        "Can I carry it forward?"
    )

    # Display conversation history
    print("Conversation History:\n")

    for message in history.messages:

        print(f"{message.type}: {message.content}")
