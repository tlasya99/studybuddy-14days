
# Day 10 - Persistent Knowledge Base with ChromaDB

## Objective
Store document chunks in ChromaDB and retrieve relevant passages using semantic search.

## Five Questions and Results

| Question | Retrieved Source | Page | Correct? |
|---|---|---|---|
| How are LLMs trained? | data/my_notes.txt | N/A | Yes/No |
| What are LLMs? | | | |
| What is the working of LLMs? | | | |
| What data is used to train LLMs? | | | |
| What can LLMs do? | | | |

## Search Comparison

- Similarity Search k=2:
- Similarity Search k=6:
- MMR Search k=2:
- MMR Search k=6:

## Observations

- Similarity search retrieves the most relevant chunks.
- Increasing k returns more chunks.
- MMR tries to provide relevant and diverse chunks.
- ChromaDB stores embeddings persistently.

## Conclusion

Successfully created a persistent knowledge base using ChromaDB
and tested semantic retrieval using similarity search and MMR.
