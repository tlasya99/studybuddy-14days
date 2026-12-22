from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv(override=True)

question = "Explain an LLM using a funny cricket example."

def test_temperature(temp):

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temp,
        max_tokens=500
    )

    response = llm.invoke(question)

    print(f"\n===== TEMPERATURE {temp} =====")

    answer = response.content

    if not answer:
        answer = response.additional_kwargs.get("reasoning_content", "")

    print(answer)


test_temperature(0)
test_temperature(1)