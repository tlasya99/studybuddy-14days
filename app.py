
import streamlit as st
from studybuddy.rag import rag_chain, get_sources
from langchain_core.messages import SystemMessage
from studybuddy.chat import chat, SYSTEM_MESSAGE
from studybuddy.chains import study_chain, summarise_chain
from studybuddy.loaders import load_all

# Page settings
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚"
)

st.title("📚 StudyBuddy")
st.write("Your friendly AI study assistant!")

# Sidebar
st.sidebar.title("Study Tools")

topic = st.sidebar.text_input("Enter a topic")

# Explain button
if st.sidebar.button("Explain"):
    if topic:
        with st.spinner("Preparing explanation..."):
            result = study_chain.invoke({
                "topic": topic,
                "level": "beginner"
            })

        st.subheader("Study Explanation")
        st.write(result)
    else:
        st.sidebar.warning("Please enter a topic.")

# Summarise notes button
if st.sidebar.button("Summarise my notes"):
    with st.spinner("Loading and summarising your notes..."):
        documents = load_all("data")

        if documents:
            text = "\n\n".join(
                document.page_content for document in documents
            )

            summary = summarise_chain.invoke({
                "text": text
            })

            st.subheader("Summary of My Notes")
            st.write(summary)
        else:
            st.warning("No PDF or text files found in the data folder.")

# Initialize chat history
if "history" not in st.session_state:
    st.session_state.history = [SYSTEM_MESSAGE]

# Display previous messages
for message in st.session_state.history:
    if isinstance(message, SystemMessage):
        continue

    role = "user" if message.type == "human" else "assistant"

    with st.chat_message(role):
        st.write(message.content)

# Chat input
if prompt := st.chat_input("Ask me anything you are studying"):

    reply, updated_history = chat(
        st.session_state.history,
        prompt
    )

    st.session_state.history = updated_history

    st.rerun()
