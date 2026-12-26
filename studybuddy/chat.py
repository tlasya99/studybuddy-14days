
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

# StudyBuddy personality
SYSTEM_MESSAGE = SystemMessage(
    content="""You are StudyBuddy, a friendly study helper
    for beginners. Explain in simple words, encourage learners,
    and ask a check-your-understanding question at the end
    of explanations."""
)


def chat(history, user_text):

    # Add user message
    history.append(HumanMessage(content=user_text))

    # Get LLM response
    reply = llm.invoke(history)

    # Store AI response
    history.append(reply)

    # Keep system message and last four messages
    history = [history[0]] + history[-4:]

    return reply, history


# Terminal chat loop
if __name__ == "__main__":

    history = [SYSTEM_MESSAGE]

    print("Welcome to StudyBuddy!")
    print("Type exit to stop.")

    while True:

        user_text = input("You: ")

        if user_text.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        reply, history = chat(history, user_text)

        print("StudyBuddy:", reply.content)
