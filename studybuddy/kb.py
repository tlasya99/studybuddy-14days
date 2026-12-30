
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.loaders import load_all


# STEP 1: Split documents into chunks
def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(docs)


# STEP 2: Create embeddings
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# STEP 3: Build Chroma index
def build_index():

    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db"
    )

    # Add documents only if the database is empty
    if not store.get(limit=1)["ids"]:

        docs = load_all("data")
        chunks = split_docs(docs)

        store.add_documents(chunks)

        print("Documents added to ChromaDB!")

    else:
        print("ChromaDB already contains documents.")

    return store


# STEP 4: Get retriever
def get_retriever(k=4, search_type="similarity"):

    store = build_index()

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )
