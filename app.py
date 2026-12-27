
import streamlit as st

from langchain_core.messages import SystemMessage
from studybuddy.chat import chat, SYSTEM_MESSAGE

st.set_page_config(page_title="StudyBuddy", page_icon="📚")

st.title("📚 StudyBuddy")
st.write("Your friendly AI study assistant!")
# Sidebar
st.sidebar.title("Study Tools")

topic = st.sidebar.text_input("Enter a topic")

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
