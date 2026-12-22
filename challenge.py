from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3,
    max_tokens=250
)

question = "Explain what an LLM is."

# Patient Teacher
print("\n--- PATIENT TEACHER ---")
reply = llm.invoke([
    ("system", "You are a patient teacher. Explain in simple words."),
    ("human", question)
])
print(reply.content)

# Strict Examiner
print("\n--- STRICT EXAMINER ---")
reply = llm.invoke([
    ("system", "You are a strict examiner. Give a precise exam-style answer."),
    ("human", question)
])
print(reply.content)

# Cricket Friend
print("\n--- CRICKET FRIEND ---")
reply = llm.invoke([
    ("system", "You are a friendly teacher. Explain everything using cricket examples."),
    ("human", question)
])
print(reply.content)