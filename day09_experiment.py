
import numpy as np

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from studybuddy.loaders import load_all


# STEP 1: Load documents
docs = load_all("data")

print("Total documents:", len(docs))


# STEP 2: Test different chunk sizes
for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(docs)

    print("\nChunk Size:", size)
    print("Number of Chunks:", len(chunks))

    for i, chunk in enumerate(chunks[:2]):
        print(f"\nChunk {i+1}:")
        print(chunk.page_content[:200])

        print("\nLast 100 characters:")
        print(chunk.page_content[-100:])


# STEP 3: Load embedding model
emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# STEP 4: Six sentences
sentences = [
    "Crop rotation improves soil fertility.",
    "Farmers grow different crops in sequence.",
    "Crop rotation helps control pests and diseases.",
    "Python is a popular programming language.",
    "The solar system contains eight planets.",
    "Football is played by two teams."
]


# STEP 5: Generate embeddings
vectors = emb.embed_documents(sentences)


# STEP 6: Cosine similarity function
def cosine(x, y):

    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


# STEP 7: Compare every sentence pair
print("\n===== COSINE SIMILARITY SCORES =====")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine(vectors[i], vectors[j])

        print("\nSentence 1:", sentences[i])
        print("Sentence 2:", sentences[j])
        print("Similarity Score:", round(float(score), 4))
