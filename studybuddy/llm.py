from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key from .env file
load_dotenv(override=True)


# Function to create and return the LLM
def get_llm():

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3,
        max_tokens=500
    )

    return llm