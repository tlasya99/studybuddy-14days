
# Day 09 - Document Chunking and Embeddings

## Today's Learning

Today I learned about document chunking,
embeddings, and cosine similarity using LangChain.

## 1. Chunk Size Experiment

I tested three different chunk sizes:

| Chunk Size | Number of Chunks | Observation |
|---|---|---|
| 300 | Add actual result | Add observation |
| 1000 | Add actual result | Add observation |
| 2000 | Add actual result | Add observation |

## 2. Embeddings

Model used:
sentence-transformers/all-MiniLM-L6-v2

I converted six sentences into numerical vectors.

Three sentences were related to Crop Rotation
and three sentences were unrelated.

## 3. Cosine Similarity

I calculated cosine similarity for all 15 sentence pairs.

Higher similarity generally indicates more related meanings.

## 4. Chosen Chunk Size

Chosen chunk size: 1000

Chunk overlap: 200

Reason:
1000 characters provides a balance between
preserving context and keeping chunks manageable.

## 5. What I Learned

- Document chunking
- Different chunk sizes
- Sentence embeddings
- Cosine similarity
- Semantic similarity

## 6. Project Progress

Created studybuddy/kb.py with:

- split_docs(docs)
- get_embeddings()

Day 09 completed!

