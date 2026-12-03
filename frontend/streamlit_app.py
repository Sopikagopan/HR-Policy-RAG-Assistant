import uuid

import requests
import streamlit as st


# Backend API URL
API_URL = "http://127.0.0.1:8000/chat"


st.set_page_config(
    page_title="HR Policy Assistant",
    page_icon="📘",
    layout="centered"
)


# Initialize session state
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


# Application heading
st.title("📘 HR Policy Assistant")

st.caption(
    "Ask questions about HR policies and the employee handbook."
)

st.info(
    "Answers are generated using the provided HR policy handbook. "
    "Please verify important decisions with the HR department."
)


# Sidebar
with st.sidebar:

    st.header("HR Assistant")

    st.write("Ask questions about:")

    st.markdown(
        """
        - Leave policies
        - Casual leave
        - Maternity leave
        - Leave without pay
        - Compensatory off
        - Employee policies
        """
    )

    if st.button("Start New Chat", use_container_width=True):

        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.messages = []

        st.rerun()


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("View Sources"):

                for source in message["sources"]:

                    st.write(
                        f"📄 {source['source']} — Page {source['page']}"
                    )


# Chat input
question = st.chat_input("Ask your HR question...")


if question:

    # Display employee question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)


    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Checking the HR handbook..."):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": question,
                        "session_id": st.session_state.session_id
                    },
                    timeout=120
                )

                response.raise_for_status()

                data = response.json()

                answer = data["answer"]
                sources = data.get("sources", [])

                st.markdown(answer)

                if sources:

                    with st.expander("View Sources"):

                        for source in sources:

                            st.write(
                                f"📄 {source['source']} — "
                                f"Page {source['page']}"
                            )

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to the backend. "
                    "Please make sure FastAPI is running."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "The request took too long. Please try again."
                )

            except requests.exceptions.HTTPError as e:

                try:
                    detail = response.json().get("detail", str(e))
                except ValueError:
                    detail = str(e)

                st.error(f"Backend error: {detail}")

            except Exception as e:

                st.error(f"Unexpected error: {str(e)}")
