from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv(override=True)

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3,
    max_tokens=200
)

reply = llm.invoke([
    ("system", "You are a patient teacher for beginners."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

print(reply.content)