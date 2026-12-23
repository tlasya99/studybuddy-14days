
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

# Three models
models = {
    "Groq Large": ChatGroq(model="openai/gpt-oss-120b"),
    "Groq Small": ChatGroq(model="openai/gpt-oss-20b"),
    "Ollama Local": ChatOllama(model="llama3.2")
}

# Same three prompts for every model
prompts = [
    "What is generative AI? Explain in simple words.",
    "What is machine learning? Give one real-life example.",
    "Explain the difference between AI and ML in three points."
]

# Compare models
for name, model in models.items():

    print("\n" + "=" * 50)
    print("MODEL:", name)
    print("=" * 50)

    for i, prompt in enumerate(prompts, start=1):

        print(f"\nPrompt {i}: {prompt}")

        try:
            start = time.perf_counter()

            response = model.invoke(prompt)

            end = time.perf_counter()

            print("Answer:", response.content)
            print("Time:", round(end - start, 2), "seconds")

        except Exception as e:
            print("Error:", str(e))
