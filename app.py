
import streamlit as st
from src.chatbot import ask_chatbot

# Page configuration
st.set_page_config(
    page_title="SimplyFI RAG Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Application heading
st.title("SimplyFI RAG Chatbot")
st.write(
    "Ask questions based on the information "
    "available in the provided dataset."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat history
if st.button("Clear Chat", type="secondary"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        # Display retrieved sources for assistant messages
        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("View Retrieved Sources"):
                for i, source in enumerate(
                    message["sources"], start=1
                ):
                    st.markdown(f"**Source {i}**")
                    st.write(
                        "Question:",
                        source["question"]
                    )
                    st.write(
                        "Similarity Score:",
                        round(source["similarity_score"], 4)
                    )
                    st.divider()

# Chat input
question = st.chat_input("Ask your question here...")

if question and question.strip():

    question = question.strip()

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate chatbot response
    with st.chat_message("assistant"):
        with st.spinner("Searching dataset and generating answer..."):

            try:
                answer, retrieved_results = ask_chatbot(question)

                st.markdown(answer)

                # Prepare source information for chat history
                sources = []

                for result in retrieved_results:
                    document = result["document"]

                    sources.append({
                        "question": document["question"],
                        "similarity_score": result["similarity_score"]
                    })

                # Display retrieved sources
                if sources:
                    with st.expander("View Retrieved Sources"):
                        for i, source in enumerate(sources, start=1):
                            st.markdown(f"**Source {i}**")
                            st.write(
                                "Question:",
                                source["question"]
                            )
                            st.write(
                                "Similarity Score:",
                                round(source["similarity_score"], 4)
                            )
                            st.divider()

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                st.error(
                    "Something went wrong while processing "
                    "your question. Please try again."
                )
                print("Application Error:", error)
