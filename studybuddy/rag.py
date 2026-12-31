
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# Get the retriever from ChromaDB
retriever = get_retriever()


# RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, an AI study assistant.\n"
        "Answer only using the provided context.\n"
        "Do not use outside knowledge.\n"
        "If the answer is not available in the context, "
        "reply exactly: I don't know from these notes.\n"
        "For every answer, mention the source filename "
        "and page number.\n\n"
        "Context:\n{context}"
    ),
    ("human", "{question}"),
])


# Format retrieved documents with source and page
def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source', 'Unknown')} "
        f"| Page: {d.metadata.get('page', 'Unknown')}]\n"
        f"{d.page_content}"
        for d in docs
    )


# Build RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


# Retrieve documents separately for displaying sources in Streamlit
def get_sources(question):
    return retriever.invoke(question)
