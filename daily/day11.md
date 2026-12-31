
# Day 11 - Retrieval Augmented Generation (RAG)

## Objective
Build a RAG chain that answers questions using my own notes.

## Concepts Learned
- Retrieval Augmented Generation (RAG)
- Document retrieval using ChromaDB
- Context-based question answering
- Source and page citations
- Handling unanswerable questions

## Implementation
- Created studybuddy/rag.py
- Connected the RAG chain to the ChromaDB retriever.
- Created a prompt that answers only from retrieved context.
- Added source filenames and page numbers.
- Added an Ask my notes mode to StudyBuddy.

## Testing
- Tested five answerable questions.
- Tested two unanswerable questions.
- Checked source filenames and page numbers.
- Verified the "I don't know from these notes" response.

## Project Update
StudyBuddy v0.2

## Outcome
Successfully implemented a Retrieval Augmented Generation
pipeline to answer questions from personal study notes.
